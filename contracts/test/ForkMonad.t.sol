// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

import {Test, console} from "forge-std/Test.sol";
import {TransferDesk} from "../src/TransferDesk.sol";
import {RefusalLedger} from "../src/RefusalLedger.sol";
import {CompliantAsset} from "../src/CompliantAsset.sol";
import {Eligibility} from "../src/Eligibility.sol";
import {PolicyGate} from "../src/PolicyGate.sol";
import {CvaDesk} from "../src/CvaDesk.sol";
import {Disclosure} from "../src/Disclosure.sol";
import {IAPass, IPolicy, APassData, Cleanverse} from "../src/ICleanverse.sol";

/// @title Fork tests against the LIVE Cleanverse deployment on Monad testnet.
///
/// @notice Every other test in this repo runs against a mock A-Pass we wrote, which
///         proves our logic is self-consistent and nothing more. These run against the
///         real registry at `0xbA82…58B9` and real credentials held by real addresses.
///         If Cleanverse changes, these break — which is the point.
///
///         Run:  forge test --match-path 'test/ForkMonad.t.sol' --fork-url https://testnet-rpc.monad.xyz
///
/// @dev    The addresses below were found by scanning, not supplied by Cleanverse.
///         `TIER5_NO_KYC` is the load-bearing one: a live, active credential with a
///         **zero KYC hash and no expiry**, which Cleanverse's own gate admits.
contract ForkMonadTest is Test {
    /// @dev Active, tier 20, real KYC hash, expiry in 2029.
    address constant REAL_HOLDER = 0x03681955065AF6EA51660dd63e7634fd0dE4d0a8;
    /// @dev Active, tier 28, sub-tier 3, real KYC hash.
    address constant REAL_HOLDER_2 = 0x83C130ed9fb92830F09ea2b30E49009EF03065Bb;
    /// @dev THE HOLE. Active, tier 5, expirationTime == 0, currentKycHash == 0x0.
    address constant TIER5_NO_KYC = 0x888895E314BF33CEeBCF5320279061aed3a5E2bd;
    /// @dev Holds no A-Pass. `ownerOf` reverts for it.
    address constant NO_PASS = 0x00000000000000000000000000000000000000A1;

    RefusalLedger ledger;
    TransferDesk desk;
    CompliantAsset asset;

    address issuer = address(0xF00D);

    function setUp() public {
        // Skips the whole suite rather than failing when run without --fork-url.
        vm.skip(block.chainid != 10143);

        ledger = new RefusalLedger();
        desk = new TransferDesk(address(ledger));

        Disclosure.Terms memory t;
        t.assetDescription = "Fork-test receivable";
        t.legalWrapper = "None - testnet";
        t.waterfall = Disclosure.Waterfall.Secured;
        t.priceBasis = Disclosure.PriceBasis.NavPerUnit;
        t.transferable = true;

        Eligibility.Rules memory r;
        r.minTier = 10;
        r.requireKyc = true; // the requirement Cleanverse's gate does not make
        r.groups = new bytes32[](0);

        asset = new CompliantAsset(
            "Fork Demo", "FDEMO", 6, issuer, Cleanverse.APASS, t, r
        );
    }

    // ------------------------------------------------- the live credential itself

    /// @notice Pin the exact live state the whole thesis rests on. If Cleanverse ever
    ///         backfills a KYC hash for this address, this test fails and we must stop
    ///         claiming the hole exists.
    function test_TheTier5HoleIsStillOpen() public view {
        APassData memory d = IAPass(Cleanverse.APASS).getAPassData(TIER5_NO_KYC);

        assertEq(d.status, Cleanverse.STATUS_ACTIVE, "credential is active");
        assertEq(d.tier, 5, "tier 5");
        assertEq(d.expirationTime, 0, "no expiry was ever set");
        assertEq(d.currentKycHash, bytes32(0), "NOTHING is behind this credential");

        // And it is a genuine, issued credential - not an empty struct from a miss.
        assertEq(
            IAPass(Cleanverse.APASS).ownerOf(Cleanverse.passId(TIER5_NO_KYC)),
            TIER5_NO_KYC,
            "the A-Pass really is held"
        );
    }

    /// @notice Positive control. A real credential must read as fully populated, or the
    ///         test above is just measuring a broken RPC and proves nothing.
    function test_PositiveControl_ARealCredentialHasSubstance() public view {
        APassData memory d = IAPass(Cleanverse.APASS).getAPassData(REAL_HOLDER);

        assertEq(d.status, Cleanverse.STATUS_ACTIVE);
        assertEq(d.tier, 20);
        assertTrue(d.currentKycHash != bytes32(0), "a real credential has KYC behind it");
        assertGt(d.expirationTime, block.timestamp, "and an expiry in the future");
    }

    // ------------------------------------------------- our gate vs. their gate

    /// @notice THE COMPARISON. Same address, same chain, same block. Cleanverse's own
    ///         Policy contract is asked whether the tier-5 zero-KYC address may transact,
    ///         and our Eligibility library is asked the same thing. They disagree, and
    ///         the disagreement is the product.
    function test_CleanverseAdmitsTheTier5AddressAndWeDoNot() public view {
        // Ours: refused, with the specific reason.
        Eligibility.Rules memory r;
        r.minTier = 10;
        r.requireKyc = true;
        r.groups = new bytes32[](0);

        Eligibility.Reason ours = Eligibility.check(Cleanverse.APASS, TIER5_NO_KYC, r);
        assertEq(
            uint256(ours),
            uint256(Eligibility.Reason.NoKycBehindIt),
            "we refuse it for having no KYC behind it"
        );

        // Theirs: asked live. Recorded rather than asserted, because it is their
        // behaviour and not ours to fix - but it must be OBSERVED, not assumed.
        (bool ok, bytes memory ret) = Cleanverse.POLICY.staticcall(
            abi.encodeWithSelector(
                IPolicy.canTransfer.selector,
                Cleanverse.AUSDC, TIER5_NO_KYC, REAL_HOLDER, uint256(1)
            )
        );
        console.log("cleanverse policy answered ok:", ok);
        if (ok && ret.length >= 32) {
            console.log("cleanverse policy canTransfer:", abi.decode(ret, (bool)));
        } else if (ret.length >= 4) {
            console.logBytes4(bytes4(ret));
        }
    }

    /// @notice The tier check alone does NOT catch it either — tier 5 fails a minTier of
    ///         10 by luck. An issuer wanting a low tier bar still gets the KYC guarantee.
    ///         This is why `requireKyc` is a separate switch and not folded into tier.
    function test_TheKycCheckIsIndependentOfTheTierCheck() public view {
        Eligibility.Rules memory lowBar;
        lowBar.minTier = 1;       // tier 5 clears this comfortably
        lowBar.requireKyc = true;
        lowBar.groups = new bytes32[](0);

        assertEq(
            uint256(Eligibility.check(Cleanverse.APASS, TIER5_NO_KYC, lowBar)),
            uint256(Eligibility.Reason.NoKycBehindIt),
            "still refused - the tier was never what caught it"
        );

        Eligibility.Rules memory noKycNeeded;
        noKycNeeded.minTier = 1;
        noKycNeeded.requireKyc = false;
        noKycNeeded.groups = new bytes32[](0);

        assertEq(
            uint256(Eligibility.check(Cleanverse.APASS, TIER5_NO_KYC, noKycNeeded)),
            uint256(Eligibility.Reason.Eligible),
            "an issuer that does not ask for KYC gets exactly what it asked for"
        );
    }

    function test_NoCredentialIsDistinguishedFromABadOne() public view {
        Eligibility.Rules memory r;
        r.minTier = 10;
        r.requireKyc = true;
        r.groups = new bytes32[](0);

        assertEq(
            uint256(Eligibility.check(Cleanverse.APASS, NO_PASS, r)),
            uint256(Eligibility.Reason.NoCredential),
            "no pass at all"
        );
        assertEq(
            uint256(Eligibility.check(Cleanverse.APASS, TIER5_NO_KYC, r)),
            uint256(Eligibility.Reason.NoKycBehindIt),
            "a pass with nothing behind it - a different failure, reported differently"
        );
    }

    // ------------------------------------------------- end to end on live state

    /// @notice The full path, against live credentials: issue to a real holder, move to
    ///         another real holder, get refused sending to the tier-5 address, and find
    ///         the refusal still on-chain afterwards.
    function test_EndToEndAgainstLiveCredentials() public {
        vm.prank(issuer);
        asset.issue(REAL_HOLDER, 1_000_000);
        assertEq(asset.balanceOf(REAL_HOLDER), 1_000_000, "issued to a live credential");

        vm.prank(REAL_HOLDER);
        asset.approve(address(desk), type(uint256).max);

        // Real holder to real holder: allowed.
        vm.prank(REAL_HOLDER);
        (bool moved,) = desk.send(address(asset), REAL_HOLDER_2, 250_000);
        assertTrue(moved, "two fully credentialed parties transact");
        assertEq(asset.balanceOf(REAL_HOLDER_2), 250_000);

        // Real holder to the tier-5 hole: refused, and it stays refused on the record.
        vm.prank(REAL_HOLDER);
        (bool moved2, uint256 id) = desk.send(address(asset), TIER5_NO_KYC, 1);
        assertFalse(moved2);
        assertEq(asset.balanceOf(TIER5_NO_KYC), 0, "the hole never receives the asset");

        RefusalLedger.Decision memory d = ledger.get(id);
        assertEq(uint256(d.outcome), uint256(RefusalLedger.Outcome.Refused));
        assertEq(d.to, TIER5_NO_KYC);
        assertEq(d.chainId, 10143, "recorded against the real chain");
        assertEq(d.blockSeen, uint64(block.number));

        (uint256 allowed, uint256 refused,,) = ledger.tallyByAsset(address(asset));
        assertEq(allowed, 1);
        assertEq(refused, 1);
    }

    /// @notice An issuer cannot mint into the hole either. Gating transfers but not
    ///         issuance is how a gated asset ends up in an ungated wallet on day one.
    function test_TheIssuerCannotMintIntoTheHole() public {
        vm.prank(issuer);
        vm.expectRevert();
        asset.issue(TIER5_NO_KYC, 1);

        assertEq(asset.balanceOf(TIER5_NO_KYC), 0);
        assertEq(asset.totalSupply(), 0);
    }

    /// @notice A holder who has become ineligible must still be able to exit. Trapping
    ///         them would be confiscation by another name.
    function test_ExitIsNeverGated() public {
        vm.prank(issuer);
        asset.issue(REAL_HOLDER, 500);

        // Simulate the credential being revoked after the fact.
        vm.mockCallRevert(
            Cleanverse.APASS,
            abi.encodeWithSelector(IAPass.ownerOf.selector, Cleanverse.passId(REAL_HOLDER)),
            "ERC721: invalid token ID"
        );

        Eligibility.Rules memory r;
        r.minTier = 10;
        r.requireKyc = true;
        r.groups = new bytes32[](0);
        assertEq(
            uint256(Eligibility.check(Cleanverse.APASS, REAL_HOLDER, r)),
            uint256(Eligibility.Reason.NoCredential),
            "now ineligible"
        );

        vm.prank(REAL_HOLDER);
        asset.redeem(500); // must not revert

        assertEq(asset.balanceOf(REAL_HOLDER), 0, "they got out");
        assertEq(asset.totalSupply(), 0);
    }

    // ------------------------------------------------- CVA: what is actually open

    /// @notice THE CVA FINDING, measured on live state. Cleanverse's Policy engine
    ///         rules on tokens it has registered and refuses to rule on anything else.
    ///         A third party cannot get a token registered, so the CVA half of the
    ///         integration is not reachable from outside Cleanverse.
    function test_CleanverseRulesOnItsOwnTokensAndNotOnOurs() public view {
        // Their token: the engine answers.
        assertTrue(PolicyGate.isRegistered(Cleanverse.AUSDC),
                   "the live A-Token is registered");
        (PolicyGate.Verdict theirs,) =
            PolicyGate.consult(Cleanverse.AUSDC, REAL_HOLDER, REAL_HOLDER_2, 1);
        assertEq(uint256(theirs), uint256(PolicyGate.Verdict.Allowed),
                 "two credentialed parties on a registered token");

        // Our token: the engine declines to look at all.
        assertFalse(PolicyGate.isRegistered(address(asset)),
                    "our asset is not registered, and we cannot register it");
        (PolicyGate.Verdict ours, bytes4 sel) =
            PolicyGate.consult(address(asset), REAL_HOLDER, REAL_HOLDER_2, 1);
        assertEq(uint256(ours), uint256(PolicyGate.Verdict.NotRegistered));
        assertEq(sel, PolicyGate.TOKEN_NOT_REGISTERED,
                 "TokenNotRegistered() - a statement about registration, not eligibility");
    }

    /// @notice And it is the SAME answer whoever the parties are, which is what proves
    ///         it is about the token rather than about anybody's credential.
    function test_UnregisteredIsAboutTheTokenNotTheParties() public view {
        (PolicyGate.Verdict a,) =
            PolicyGate.consult(address(asset), REAL_HOLDER, REAL_HOLDER_2, 1);
        (PolicyGate.Verdict b,) =
            PolicyGate.consult(address(asset), NO_PASS, TIER5_NO_KYC, 999999);

        assertEq(uint256(a), uint256(PolicyGate.Verdict.NotRegistered));
        assertEq(uint256(b), uint256(PolicyGate.Verdict.NotRegistered),
                 "a fully ineligible pair gets the same answer as a fully eligible one");
    }

    /// @notice The second blocker: a wrapper contract cannot hold a registered A-Token,
    ///         so wrapping one is not a route either. Our own deployed contracts have
    ///         no A-Pass, and the registry exposes no mint path.
    function test_AContractCannotReceiveARegisteredAToken() public view {
        (PolicyGate.Verdict v, bytes4 sel) =
            PolicyGate.consult(Cleanverse.AUSDC, REAL_HOLDER, address(asset), 1);

        assertEq(uint256(v), uint256(PolicyGate.Verdict.Refused));
        assertEq(sel, Cleanverse.NO_A_PASS,
                 "a plain contract holds no A-Pass, so it cannot be a recipient");
    }

    /// @notice CvaDesk gives Cleanverse's OWN registered assets the durable refusal
    ///         their stack cannot produce — which is the integration that IS available.
    function test_CvaDeskRecordsCleanversesVerdictOnItsOwnToken() public {
        CvaDesk cva = new CvaDesk(address(ledger));
        assertEq(ledger.total(), 0);

        // A real refusal from their engine, on their own registered token.
        (PolicyGate.Verdict v, uint256 id) =
            cva.observe(Cleanverse.AUSDC, REAL_HOLDER, NO_PASS, 1);

        assertEq(uint256(v), uint256(PolicyGate.Verdict.Refused));
        RefusalLedger.Decision memory d = ledger.get(id);
        assertEq(uint256(d.outcome), uint256(RefusalLedger.Outcome.Refused));
        assertEq(d.selector, Cleanverse.NO_A_PASS,
                 "the record carries CLEANVERSE's own selector, verbatim");
        assertEq(d.asset, Cleanverse.AUSDC, "recorded against THEIR token");
    }

    /// @notice And an unregistered token is recorded NotObservable on live state too,
    ///         never as a refusal.
    function test_CvaDeskRecordsUnregisteredAsNotObservableOnLiveState() public {
        CvaDesk cva = new CvaDesk(address(ledger));
        (PolicyGate.Verdict v, uint256 id) =
            cva.observe(address(asset), REAL_HOLDER, REAL_HOLDER_2, 1);

        assertEq(uint256(v), uint256(PolicyGate.Verdict.NotRegistered));
        assertEq(uint256(ledger.get(id).outcome),
                 uint256(RefusalLedger.Outcome.NotObservable),
                 "declining to look is not refusing");
    }
}
