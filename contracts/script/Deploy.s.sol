// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

import {Script, console} from "forge-std/Script.sol";
import {RefusalLedger} from "../src/RefusalLedger.sol";
import {TransferDesk} from "../src/TransferDesk.sol";
import {CompliantAsset} from "../src/CompliantAsset.sol";
import {Disclosure} from "../src/Disclosure.sol";
import {Eligibility} from "../src/Eligibility.sol";
import {Cleanverse} from "../src/ICleanverse.sol";

/// Deploy the full stack.
///
///   # dry run — no key, no funds, nothing spent. Proves the script before paying gas.
///   forge script script/Deploy.s.sol --rpc-url monad_testnet
///
///   # local fork, full broadcast, still free
///   anvil --fork-url https://testnet-rpc.monad.xyz --port 8546 --silent &
///   forge script script/Deploy.s.sol --rpc-url http://127.0.0.1:8546 --broadcast \
///     --private-key 0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80
///
///   # Monad testnet — needs a funded key
///   forge script script/Deploy.s.sol --rpc-url monad_testnet --broadcast \
///     --private-key $PRIVATE_KEY
///
/// @dev A local-fork broadcast writes a receipt to broadcast/ that LOOKS like a real
///      deployment — same chain id, status 0x1 — but the transaction does not exist on
///      Monad. Tell them apart by the deployer: anvil's default account is
///      0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266. Always confirm with
///      `cast code <addr> --rpc-url https://testnet-rpc.monad.xyz` before believing it.
contract Deploy is Script {
    function run()
        external
        returns (RefusalLedger ledger, TransferDesk desk, CompliantAsset asset)
    {
        vm.startBroadcast();

        ledger = new RefusalLedger();

        // The desk is what makes a refusal durable. It routes transfers, records the
        // decision either way, and deliberately does NOT revert when refused — a revert
        // would roll its own record back. See TransferDesk for why that trade is forced.
        desk = new TransferDesk(address(ledger));

        // Stated honestly even though this is a demo. An issuer that will not say where
        // a holder ranks on insolvency cannot deploy at all — and we hold ourselves to
        // the same rule we enforce on everyone else.
        Disclosure.Terms memory terms = Disclosure.Terms({
            assetDescription: "Demonstration receivable. Not a claim on any real asset.",
            legalWrapper: "None. Testnet demonstration, not an instrument.",
            custodian: "",
            attestationUri: "",
            waterfall: Disclosure.Waterfall.Unsecured,
            priceBasis: Disclosure.PriceBasis.LastTrade,
            redemptionDays: 0, // no redemption offered — stated, never implied
            transferable: true
        });

        // requireKyc is the whole point: it rejects the live tier-5 credential that
        // Cleanverse's own gate admits. Deploying makes that difference observable
        // on-chain rather than only inside a test.
        Eligibility.Rules memory rules = Eligibility.Rules({
            minTier: 10,
            minSubTier: 0,
            requireKyc: true,
            requireExpiry: false,
            groups: new bytes32[](0)
        });

        asset = new CompliantAsset(
            "Gatecheck Demo Receivable",
            "GDEMO",
            6,
            msg.sender,        // issuer
            Cleanverse.APASS,  // live Cleanverse A-Pass registry on Monad
            terms,
            rules
        );

        vm.stopBroadcast();

        console.log("chain id       ", block.chainid);
        console.log("deployer       ", msg.sender);
        console.log("RefusalLedger  ", address(ledger));
        console.log("TransferDesk   ", address(desk));
        console.log("CompliantAsset ", address(asset));
        console.log("A-Pass (read)  ", Cleanverse.APASS);
        console.log("Policy (read)  ", Cleanverse.POLICY);
    }
}
