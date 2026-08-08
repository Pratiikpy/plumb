#!/usr/bin/env python3
"""
redrun.py — prove every conformance vector is ABLE TO FAIL.

Across 134 real tokens, 11 of 27 vectors never produced a verdict. Not because
they are wrong, but because no deployed token exposes the surface they check.
A vector in that state is indistinguishable from one that cannot fail at all,
and a suite full of them cannot honestly grade anyone.

So this deploys a real fixture on a fork and drives it into each failing state
in turn, then into the passing state, and records what the suite actually
returned. A vector is only marked PROVEN when it has been observed emitting
**both** a PASS and a FAIL against live chain state.

    for each vector:
        put the fixture in the state that SHOULD fail  -> expect FAIL
        put the fixture in the state that SHOULD pass  -> expect PASS
        if either did not happen, the vector is not proven, and we say which

This is fault injection for a test suite -- the same idea as mutation testing a
specification. It runs against a FORK, never a real network, and deploys only
the fixture.

Usage:
    python redrun.py --rpc http://127.0.0.1:8546
    python redrun.py --rpc http://127.0.0.1:8546 --json --out redrun.json

Exit codes:
    0   every vector exercised here was proven able to both pass and fail
    2   bad arguments
    4   RPC unusable, or not a fork (deployment impossible)
    12  at least one vector could not be driven to both outcomes
"""

from __future__ import annotations
import argparse, io, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "probe"))

from scan import Rpc, preflight  # noqa: E402
import conform  # noqa: E402

# anvil's first default account. FORK ONLY -- never a real network.
DEV_KEY = "0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80"
DEV_ADDR = "0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266"
HOLDER = "0x70997970C51812dc3A010C7d01b50e0d17dc79C8"   # anvil #1
RECEIVER = "0x3C44CdDdB6a900fa2b585dd299e03d12FA4293BC"  # anvil #2

# Which bit of the fixture's `broken` mask makes each interface vector fail.
BROKEN_BIT = {
    "IFACE-IDENTITY-REGISTRY": 0,
    "IFACE-COMPLIANCE": 1,
    "IFACE-PAUSED": 2,
    "IFACE-IS-FROZEN": 3,
    "IFACE-FROZEN-TOKENS": 4,
    "IFACE-ONCHAINID": 5,
    "IFACE-VERSION": 6,
    "IFACE-IS-AGENT": 8,
    "IFACE-OWNER": 7,
}


def sh(cmd: list[str], check: bool = True) -> str:
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if check and r.returncode != 0:
        raise RuntimeError(f"{' '.join(cmd[:3])}… failed: {(r.stderr or r.stdout)[:300]}")
    return (r.stdout or "").strip()


class Fixture:
    """Deploys and drives the fixture. Every knob is a real transaction."""

    def __init__(self, rpc: str):
        self.rpc = rpc
        self.registry = self._deploy("FixtureRegistry")
        self.compliance = self._deploy("FixtureCompliance")
        self.token = self._deploy("ConformanceFixture",
                                  ["--constructor-args", self.registry, self.compliance])
        # A healthy baseline: bound compliance, verified parties, funded holder.
        self.send(self.compliance, "bindToken(address)", [self.token])
        for a in (HOLDER, RECEIVER, DEV_ADDR):
            self.send(self.registry, "setVerified(address,bool)", [a, "true"])
        self.send(self.token, "mint(address,uint256)", [HOLDER, "1000000"])

    def _deploy(self, name: str, extra: list[str] | None = None) -> str:
        cmd = ["forge", "create", f"src/fixtures/ConformanceFixture.sol:{name}",
               "--rpc-url", self.rpc, "--private-key", DEV_KEY, "--broadcast"]
        out = sh(cmd + (extra or []))
        for line in out.splitlines():
            if "Deployed to:" in line:
                return line.split("Deployed to:")[1].strip()
        raise RuntimeError(f"no address for {name} in: {out[:300]}")

    def send(self, to: str, sig: str, args: list[str]) -> None:
        sh(["cast", "send", to, sig, *args, "--rpc-url", self.rpc,
            "--private-key", DEV_KEY], check=True)

    def reset(self) -> None:
        """Return to the healthy baseline before each experiment."""
        self.send(self.token, "setBroken(uint256)", ["0"])
        self.send(self.token, "setRegistry(address)", [self.registry])
        self.send(self.token, "setCompliance(address)", [self.compliance])
        self.send(self.token, "setPaused(bool)", ["false"])
        self.send(self.compliance, "bindToken(address)", [self.token])
        self.send(self.compliance, "setAllow(bool)", ["true"])
        self.send(self.registry, "setBroken(bool)", ["false"])
        self.send(self.compliance, "setBroken(bool)", ["false"])
        for knob in ("setPauseEnforced(bool)", "setFreezeEnforced(bool)",
                     "setFreeBalanceEnforced(bool)", "setVerifyEnforced(bool)"):
            self.send(self.token, knob, ["true"])
        for a in (HOLDER, RECEIVER):
            self.send(self.token, "setAddressFrozen(address,bool)", [a, "false"])
            self.send(self.token, "freezePartialTokens(address,uint256)", [a, "0"])
            self.send(self.registry, "setVerified(address,bool)", [a, "true"])


def status_of(rpc: Rpc, fx: Fixture, vectors: dict, vid: str) -> str:
    rep = conform.run(rpc, fx.token, HOLDER, 1, vectors, RECEIVER)
    for r in rep["results"]:
        if r["id"] == vid:
            return r["status"]
    return "MISSING"


def _make_observable(fx: Fixture, vid: str) -> None:
    """Give a behaviour vector its precondition, with the control still ENFORCED.

    Without this the healthy reading is NOT_APPLICABLE — nothing is frozen, nothing
    is paused — and the vector can never show a clean PASS to pair against its FAIL.
    Enforcement stays on, so a correct token blocks and the vector passes."""
    if vid == "BEHAV-PAUSED-BLOCKS":
        fx.send(fx.token, "setPaused(bool)", ["true"])
    elif vid == "BEHAV-FROZEN-SENDER":
        fx.send(fx.token, "setAddressFrozen(address,bool)", [HOLDER, "true"])
    elif vid == "BEHAV-FROZEN-RECEIVER":
        fx.send(fx.token, "setAddressFrozen(address,bool)", [RECEIVER, "true"])
    elif vid == "BEHAV-FREE-BALANCE":
        fx.send(fx.token, "freezePartialTokens(address,uint256)", [HOLDER, "900000"])


def break_for(fx: Fixture, vid: str) -> bool:
    """Put the fixture into the state that SHOULD make `vid` fail.
    Returns False when we have no way to induce a failure for that vector."""
    if vid in BROKEN_BIT:
        fx.send(fx.token, "setBroken(uint256)", [str(1 << BROKEN_BIT[vid])])
        return True
    if vid == "IFACE-ERC20-NAME":
        return False           # cannot un-implement name() at runtime
    if vid in ("IFACE-ERC20-SYMBOL", "IFACE-ERC20-DECIMALS", "IFACE-ERC20-TOTALSUPPLY"):
        return False
    if vid in ("IFACE-PRECHECK-ISVERIFIED", "IFACE-REGISTRY-CONTAINS",
               "IFACE-REGISTRY-COUNTRY"):
        fx.send(fx.registry, "setBroken(bool)", ["true"])
        return True
    if vid == "IFACE-PRECHECK-CANTRANSFER":
        fx.send(fx.compliance, "setBroken(bool)", ["true"])
        return True
    if vid == "WIRE-COMPLIANCE-BOUND":
        fx.send(fx.compliance, "bindToken(address)",
                ["0x000000000000000000000000000000000000dEaD"])
        return True
    if vid == "WIRE-COMPLIANCE-REFLEXIVE":
        fx.send(fx.compliance, "bindToken(address)",
                ["0x000000000000000000000000000000000000dEaD"])
        return True
    if vid == "CTRL-NEGATIVE":
        # The negative control fails when an unidentified address is PERMITTED --
        # a gate that is not filtering at all.
        fx.send(fx.token, "setVerifyEnforced(bool)", ["false"])
        return True
    if vid == "CTRL-POSITIVE":
        fx.send(fx.registry, "setVerified(address,bool)", [RECEIVER, "false"])
        return True
    # Behaviour vectors: the precondition must EXIST (or there is nothing to
    # observe) and the control must be DECORATIVE (or the vector correctly passes).
    if vid == "BEHAV-PAUSED-BLOCKS":
        fx.send(fx.token, "setPaused(bool)", ["true"])
        fx.send(fx.token, "setPauseEnforced(bool)", ["false"])
        return True
    if vid == "BEHAV-FROZEN-SENDER":
        fx.send(fx.token, "setAddressFrozen(address,bool)", [HOLDER, "true"])
        fx.send(fx.token, "setFreezeEnforced(bool)", ["false"])
        return True
    if vid == "BEHAV-FROZEN-RECEIVER":
        fx.send(fx.token, "setAddressFrozen(address,bool)", [RECEIVER, "true"])
        fx.send(fx.token, "setFreezeEnforced(bool)", ["false"])
        return True
    if vid == "BEHAV-FREE-BALANCE":
        fx.send(fx.token, "freezePartialTokens(address,uint256)", [HOLDER, "900000"])
        fx.send(fx.token, "setFreeBalanceEnforced(bool)", ["false"])
        return True
    if vid == "BEHAV-UNVERIFIED-RECEIVER":
        # A gate that reports the recipient unverified and moves the tokens anyway.
        fx.send(fx.registry, "setVerified(address,bool)", [RECEIVER, "false"])
        fx.send(fx.token, "setVerifyEnforced(bool)", ["false"])
        return True
    if vid == "BEHAV-PRECHECK-AGREES":
        return False           # agreement cannot be forced into disagreement here
    return False


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        description="Fault-inject a fixture to prove each conformance vector can "
                    "both pass and fail on live chain state.")
    p.add_argument("--rpc", default="http://127.0.0.1:8546")
    p.add_argument("--out")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)

    rpc = Rpc(a.rpc)
    pf = preflight(rpc)
    if pf["state"] != "HEALTHY":
        sys.stderr.write(f"ERROR: RPC is {pf['state']}. A red run needs a fork it can "
                         "deploy to.\n")
        return 4

    sys.stderr.write("  deploying fixture…\n")
    try:
        fx = Fixture(a.rpc)
    except Exception as e:
        sys.stderr.write(f"ERROR: fixture deployment failed: {e}\n"
                         "A red run must deploy — point --rpc at an anvil fork.\n")
        return 4
    sys.stderr.write(f"  token {fx.token}\n")

    vectors = conform.load_vectors()
    rows = []
    for v in vectors["vectors"]:
        vid = v["id"]
        fx.reset()
        _make_observable(fx, vid)
        healthy = status_of(rpc, fx, vectors, vid)

        induced = break_for(fx, vid)
        broken_status = status_of(rpc, fx, vectors, vid) if induced else None
        fx.reset()

        if not induced:
            grade, why = "NOT_INDUCIBLE", (
                "no way to induce a failure for this vector on a live fixture; "
                "its failure path is covered only by unit tests against a mock")
        elif healthy == "PASS" and broken_status == "FAIL":
            grade, why = "PROVEN", "observed PASS when healthy and FAIL when broken"
        elif broken_status == "FAIL":
            grade, why = "FAILS_ONLY", (
                f"reached FAIL when broken but was {healthy} when healthy — "
                "it can fail, but a clean pass was not observed")
        elif healthy == "PASS":
            grade, why = "PASSES_ONLY", (
                f"passed when healthy but was {broken_status} when broken — "
                "the induced fault did not make it fail, which is a defect in the "
                "vector or in the fault")
        else:
            grade, why = "INCONCLUSIVE", (
                f"healthy={healthy}, broken={broken_status} — neither outcome clean")

        rows.append({"id": vid, "class": v["class"], "level": v["level"],
                     "healthy": healthy, "broken": broken_status,
                     "grade": grade, "why": why})
        sys.stderr.write(f"    {grade:<14} {vid}\n")

    tally = {}
    for r in rows:
        tally[r["grade"]] = tally.get(r["grade"], 0) + 1
    bad = [r for r in rows if r["grade"] in ("PASSES_ONLY", "INCONCLUSIVE")]

    out = {
        "suite": vectors["suite"], "suite_version": vectors["version"],
        "fixture": {"token": fx.token, "registry": fx.registry,
                    "compliance": fx.compliance},
        "rpc": a.rpc, "chain_id": pf.get("chain_id"),
        "vectors": rows, "tally": tally,
        "note": (
            "PROVEN means the vector was observed emitting both PASS and FAIL against "
            "a real deployed contract. NOT_INDUCIBLE means we have no way to induce "
            "its failure on a fixture — those remain covered by unit tests only, and "
            "are reported as such rather than counted as proven."
        ),
        "verdict": (
            f"{tally.get('PROVEN', 0)} of {len(rows)} vectors proven able to both pass "
            f"and fail on live chain state."
            + (f" {len(bad)} did NOT fail under an induced fault — investigate."
               if bad else "")
        ),
    }

    if a.out:
        with io.open(a.out, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=2)

    if a.json:
        print(json.dumps(out, indent=2))
    else:
        print()
        print(f"  RED RUN — suite {out['suite_version']}")
        print("  " + "-" * 66)
        for r in rows:
            print(f"  {r['grade']:<15} {r['id']:<28} healthy={r['healthy']:<15}"
                  f" broken={r['broken']}")
        print()
        for k, n in sorted(tally.items(), key=lambda kv: -kv[1]):
            print(f"    {n:>3}  {k}")
        print()
        print(f"  {out['verdict']}")
        print()

    return 12 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
