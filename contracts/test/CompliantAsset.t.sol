// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

import {Test} from "forge-std/Test.sol";
import {CompliantAsset} from "../src/CompliantAsset.sol";
import {Eligibility} from "../src/Eligibility.sol";
import {Disclosure} from "../src/Disclosure.sol";
import {APassData} from "../src/ICleanverse.sol";

/// @notice A stand-in A-Pass registry. Lets us construct credential shapes that exist
///         on the real chain — including the tier-5 zero-KYC one — without needing a
///         fork for every case.
contract MockAPass {
    mapping(address => APassData) private _d;
    mapping(address => bool) private _has;

    function grant(address who, APassData memory d) external {
        _d[who] = d;
        _has[who] = true;
    }

    function revoke(address who) external { _has[who] = false; }

    function getAPassData(address who) external view returns (APassData memory) {
        return _d[who];
    }

    function ownerOf(uint256 tokenId) external view returns (address) {
        address who = address(uint160(tokenId));
        require(_has[who], "ERC721: invalid token ID");
        return who;
    }
}

contract CompliantAssetTest is Test {
    MockAPass apass;
    CompliantAsset asset;

    address issuer = address(0x1);
    address alice  = address(0xA11CE);
    address bob    = address(0xB0B);
    address mallory = address(0xBAD);

    function setUp() public {
        apass = new MockAPass();

        _grantGoodPass(alice, 20);
        _grantGoodPass(bob, 20);
        // mallory gets nothing

        asset = new CompliantAsset(
            "Test Receivable", "TRCV", 6, issuer, address(apass), _terms(), _rules()
        );

        vm.prank(issuer);
        asset.issue(alice, 1_000_000);
    }

    // ------------------------------------------------------------------ helpers

    function _grantGoodPass(address who, uint256 tier) internal {
        APassData memory d;
        d.status = 1;
        d.tier = tier;
        d.subTier = 1;
        d.group = bytes32("28");
        d.expirationTime = block.timestamp + 365 days;
        d.currentKycHash = keccak256(abi.encode(who));
        apass.grant(who, d);
    }

    function _terms() internal pure returns (Disclosure.Terms memory t) {
        t.assetDescription = "A buyer-approved invoice receivable";
        t.legalWrapper = "Test SPV Ltd, series 1";
        t.custodian = "Test Custody";
        t.attestationUri = "ipfs://attestation";
        t.waterfall = Disclosure.Waterfall.Secured;
        t.priceBasis = Disclosure.PriceBasis.NavPerUnit;
        t.redemptionDays = 5;
        t.transferable = true;
    }

    function _rules() internal pure returns (Eligibility.Rules memory r) {
        r.minTier = 10;
        r.requireKyc = true;
        r.groups = new bytes32[](0);
    }

    // ------------------------------------------------------------------ disclosure

    function test_CannotIssueAnAssetThatHidesTheInsolvencyAnswer() public {
        Disclosure.Terms memory t = _terms();
        t.waterfall = Disclosure.Waterfall.Unstated;
        vm.expectRevert(Disclosure.WaterfallMustBeStated.selector);
        new CompliantAsset("X", "X", 6, issuer, address(apass), t, _rules());
    }

    function test_CannotIssueAnAssetThatHidesWhatThePriceMeans() public {
        Disclosure.Terms memory t = _terms();
        t.priceBasis = Disclosure.PriceBasis.Unstated;
        vm.expectRevert(Disclosure.PriceBasisMustBeStated.selector);
        new CompliantAsset("X", "X", 6, issuer, address(apass), t, _rules());
    }

    function test_TheThreeAnswersArePlainLanguage() public view {
        assertGt(bytes(asset.insolvencyAnswer()).length, 40);
        assertGt(bytes(asset.priceAnswer()).length, 20);
        assertGt(bytes(asset.redemptionAnswer()).length, 20);
    }

    function test_UnstatedWaterfallDoesNotFlatterTheIssuer() public pure {
        string memory s = Disclosure.describeWaterfall(Disclosure.Waterfall.Unstated);
        assertGt(bytes(s).length, 0);
        // must tell the reader to assume the worst, not stay silent
        assertEq(s, "The issuer has not stated where you rank on insolvency. Assume unsecured.");
    }

    // ------------------------------------------------------------------ the gate

    function test_EligibleHolderCanTransfer() public {
        vm.prank(alice);
        asset.transfer(bob, 100);
        assertEq(asset.balanceOf(bob), 100);
    }

    function test_TransferToUncredentialedIsRefusedNamingThem() public {
        vm.prank(alice);
        vm.expectRevert(abi.encodeWithSelector(
            CompliantAsset.NotEligible.selector,
            mallory,
            Eligibility.Reason.NoCredential,
            "no A-Pass credential"
        ));
        asset.transfer(mallory, 100);
    }

    /// @notice The one-sided-gate fix. A sender who LOSES eligibility after buying can
    ///         no longer move the asset onward — which is exactly what does not happen
    ///         on a real secondary venue today.
    function test_GateStillAppliesAfterIssuance() public {
        vm.prank(alice);
        asset.transfer(bob, 100);

        apass.revoke(bob);

        vm.prank(bob);
        vm.expectRevert();
        asset.transfer(alice, 50);
    }

    function test_FrozenCredentialCannotSend() public {
        APassData memory d;
        d.status = 2; // frozen
        d.tier = 20;
        d.currentKycHash = keccak256("x");
        d.expirationTime = block.timestamp + 1 days;
        apass.grant(alice, d);

        vm.prank(alice);
        vm.expectRevert();
        asset.transfer(bob, 1);
    }

    function test_ExpiredCredentialCannotSend() public {
        APassData memory d;
        d.status = 1;
        d.tier = 20;
        d.currentKycHash = keccak256("x");
        d.expirationTime = block.timestamp + 10;
        apass.grant(alice, d);

        vm.warp(block.timestamp + 11);

        vm.prank(alice);
        vm.expectRevert();
        asset.transfer(bob, 1);
    }

    /// @notice THE TIER-5 HOLE, as a unit test. A credential with no KYC behind it is
    ///         admitted by Cleanverse's live gate and rejected by this one.
    function test_CredentialWithNoKycBehindItIsRefused() public {
        APassData memory d;
        d.status = 1;
        d.tier = 20;                       // high enough
        d.currentKycHash = bytes32(0);     // but nothing behind it
        d.expirationTime = block.timestamp + 365 days;
        apass.grant(mallory, d);

        (bool ok, address who, Eligibility.Reason why) =
            asset.checkTransfer(alice, mallory, 1);
        assertFalse(ok);
        assertEq(who, mallory);
        assertEq(uint256(why), uint256(Eligibility.Reason.NoKycBehindIt));
    }

    function test_TierFloorApplies() public {
        APassData memory d;
        d.status = 1;
        d.tier = 5;                        // below minTier of 10
        d.currentKycHash = keccak256("x");
        d.expirationTime = block.timestamp + 365 days;
        apass.grant(mallory, d);

        (bool ok,, Eligibility.Reason why) = asset.checkTransfer(alice, mallory, 1);
        assertFalse(ok);
        assertEq(uint256(why), uint256(Eligibility.Reason.TierTooLow));
    }

    // ------------------------------------------------------------------ preflight

    function test_CheckTransferAgreesWithTheActualTransfer() public {
        (bool ok,,) = asset.checkTransfer(alice, bob, 100);
        assertTrue(ok);
        vm.prank(alice);
        asset.transfer(bob, 100);

        (bool ok2,,) = asset.checkTransfer(alice, mallory, 100);
        assertFalse(ok2);
        vm.prank(alice);
        vm.expectRevert();
        asset.transfer(mallory, 100);
    }

    function test_CheckTransferCatchesInsufficientBalance() public {
        (bool ok,,) = asset.checkTransfer(alice, bob, 999_999_999);
        assertFalse(ok, "must not claim a transfer is allowed when the balance is short");
    }

    // ------------------------------------------------------------------ issuance

    function test_OnlyIssuerCanIssue() public {
        vm.prank(alice);
        vm.expectRevert(CompliantAsset.OnlyIssuer.selector);
        asset.issue(alice, 1);
    }

    function test_IssuerCannotMintIntoAnIneligibleWallet() public {
        vm.prank(issuer);
        vm.expectRevert();
        asset.issue(mallory, 1);
    }

    // ------------------------------------------------------------------ exit

    /// @notice An ineligible holder must STILL be able to exit. Trapping them is
    ///         confiscation by another name.
    function test_IneligibleHolderCanStillRedeem() public {
        apass.revoke(alice);
        uint256 before = asset.totalSupply();

        vm.prank(alice);
        asset.redeem(400_000);

        assertEq(asset.balanceOf(alice), 600_000);
        assertEq(asset.totalSupply(), before - 400_000);
    }

    function test_NobodyCanRedeemOnYourBehalf() public {
        vm.prank(mallory);
        vm.expectRevert();
        asset.redeem(1);
    }

    // ------------------------------------------------------------------ no backdoor

    /// @notice The issuer must have NO way to move or seize a holder's balance. This is
    ///         asserted by absence: if any of these selectors ever exists, it fails.
    function test_IssuerHasNoConfiscationPath() public {
        string[6] memory backdoors = [
            "forceTransfer(address,address,uint256)",
            "seize(address,uint256)",
            "freeze(address)",
            "pause()",
            "burnFrom(address,uint256)",
            "rescue(address,uint256)"
        ];
        for (uint256 i; i < backdoors.length; ++i) {
            (bool ok,) = address(asset).call(
                abi.encodeWithSignature(backdoors[i], alice, bob, uint256(1))
            );
            assertFalse(ok, backdoors[i]);
        }
        // and the balance is untouched
        assertEq(asset.balanceOf(alice), 1_000_000);
    }

    function test_TermsAreNotRewritable() public {
        (bool ok,) = address(asset).call(
            abi.encodeWithSignature("setTerms(uint8)", uint8(1))
        );
        assertFalse(ok, "terms must be immutable");
    }

    // ------------------------------------------------------------------ erc20

    function test_ApproveAndTransferFromRespectTheGate() public {
        vm.prank(alice);
        asset.approve(bob, 500);

        vm.prank(bob);
        asset.transferFrom(alice, bob, 500);
        assertEq(asset.balanceOf(bob), 500);

        vm.prank(alice);
        asset.approve(bob, 500);
        vm.prank(bob);
        vm.expectRevert();
        asset.transferFrom(alice, mallory, 500);
    }

    function test_TransferFromWithoutAllowanceFails() public {
        vm.prank(bob);
        vm.expectRevert();
        asset.transferFrom(alice, bob, 1);
    }

    function testFuzz_BalancesAlwaysSumToTotalSupply(uint96 amount) public {
        amount = uint96(bound(amount, 0, 1_000_000));
        vm.prank(alice);
        asset.transfer(bob, amount);
        assertEq(asset.balanceOf(alice) + asset.balanceOf(bob), asset.totalSupply());
    }

    function test_NonTransferableAssetBlocksSecondary() public {
        Disclosure.Terms memory t = _terms();
        t.transferable = false;
        CompliantAsset locked =
            new CompliantAsset("L", "L", 6, issuer, address(apass), t, _rules());

        vm.prank(issuer);
        locked.issue(alice, 100);

        vm.prank(alice);
        vm.expectRevert(CompliantAsset.NotTransferable.selector);
        locked.transfer(bob, 1);

        // but exit still works
        vm.prank(alice);
        locked.redeem(100);
        assertEq(locked.balanceOf(alice), 0);
    }
}
