#!/usr/bin/env python3
"""Audit the frozen packet artifacts and provide a pure two-seat receipt merge."""

import argparse
from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import subprocess


FREEZE = "1377c1a0abbd2b4e3fee63c798f00de593e2568f"
ROOT = Path(__file__).resolve().parents[4]
DATA = (Path(__file__).resolve().parent.parent / "data").relative_to(ROOT).as_posix()
MANIFEST = f"{DATA}/manifest_130_draft_key_edits.json"
SCHEMA = f"{DATA}/review_schema.json"
PACKET_IDS = tuple(f"{split}_b{n}" for split in ("orig", "var") for n in range(1, 5))
EXPECTED_COUNTS = {("K1", "orig"): 37, ("K1", "var"): 93, ("K2", "orig"): 5}
TOTAL_ITEMS = sum(EXPECTED_COUNTS.values())
SEAT_PINS = {
    "astra_ultra": ("gpt-6-astra", "ultra"),
    "fable51_max": ("claude-fable-5-1", "max"),
}
# Increasing precedence, as in the frozen Experiment 12 rescoring policy.
VERDICTS = (
    "ACCEPT",
    "ACCEPT_WITH_CONVENTION_CAVEAT",
    "REJECT_K0_ALREADY_CORRECT",
    "REJECT_K1_WRONG_OR_INCOMPLETE",
)


@dataclass(frozen=True)
class PacketSpec:
    sha256: str
    audit_ids: tuple[str, ...]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def item_hashes(audit_ids):
    return [digest(audit_id.encode("utf-8")) for audit_id in audit_ids]


def check_packets(manifest_bytes, packet_bytes):
    """Compare raw-byte hashes and count the frozen roster using hashed IDs."""
    manifest = json.loads(manifest_bytes)
    expected = manifest["packets"]
    require(set(packet_bytes) == set(expected) == set(PACKET_IDS), "packet set mismatch")
    manifest_items = manifest["items"]
    manifest_ids = Counter(item_hashes(item["audit_id"] for item in manifest_items))
    require(
        len(manifest_ids) == len(manifest_items) == manifest["total_audit_items"] == TOTAL_ITEMS,
        "manifest item count or uniqueness mismatch",
    )

    counts = Counter()
    packet_ids = Counter()
    packet_summary = {}
    for name in PACKET_IDS:
        raw = packet_bytes[name]
        packet_hash = digest(raw)
        spec = expected[name]
        require(packet_hash == spec["sha256"], f"{name}: packet SHA-256 mismatch")
        packet = json.loads(raw)
        items = packet["items"]
        ids = item_hashes(item["audit_id"] for item in items)
        require(packet["packet_id"] == name, f"{name}: packet label mismatch")
        require(len(ids) == packet["n_items"] == spec["n_items"], f"{name}: item count mismatch")
        require(
            ids == item_hashes(packet["audit_ids"]) == item_hashes(spec["audit_ids"]),
            f"{name}: hashed roster mismatch",
        )
        packet_ids.update(ids)
        counts.update((item["key_set"], item["split"]) for item in items)
        packet_summary[name] = {"sha256": packet_hash, "items": len(ids)}

    require(packet_ids == manifest_ids, "packet roster does not partition the manifest")
    require(counts == EXPECTED_COUNTS, "key-set or split totals mismatch")
    return {
        "manifest_sha256": digest(manifest_bytes),
        "packet_count": len(packet_summary),
        "item_count": sum(counts.values()),
        "item_counts": {f"{key}_{split}": n for (key, split), n in counts.items()},
        "packets": packet_summary,
    }


def merge_receipts(packets: dict[str, PacketSpec], receipts: list[dict]) -> dict[str, list[str]]:
    """Group audit IDs by merged verdict after validating all normalized receipts.

    The caller supplies the trusted roster and receipts derived from verified run
    evidence. This function performs consistency checks and does not establish
    runtime provenance, entitlement, or eligibility.
    """
    require(set(packets) == set(PACKET_IDS), "expected roster must contain all eight packets")
    ids = [audit_id for packet in packets.values() for audit_id in packet.audit_ids]
    require(len(ids) == len(set(ids)) == TOTAL_ITEMS, "expected roster must have 135 unique IDs")
    expected = {(seat, packet_id) for seat in SEAT_PINS for packet_id in PACKET_IDS}
    seen = set()
    runs = set()
    reviews = {seat: {} for seat in SEAT_PINS}
    for receipt in receipts:
        seat = receipt.get("seat")
        packet_id = receipt.get("packet_id")
        require(isinstance(seat, str) and isinstance(packet_id, str), "invalid receipt identity")
        identity = (seat, packet_id)
        require(identity in expected, "unexpected seat or packet receipt")
        label = f"{seat}/{packet_id}"
        require(identity not in seen, f"{label}: duplicate packet receipt")

        run_id = receipt.get("run_id")
        require(isinstance(run_id, str) and bool(run_id.strip()), f"{label}: missing run ID")
        require(run_id not in runs, f"{label}: duplicate run ID")
        pin = (receipt.get("verified_model"), receipt.get("verified_effort"))
        require(pin == SEAT_PINS[seat], f"{label}: wrong or unverified model or thinking effort")
        require(
            type(receipt.get("returncode")) is int and receipt["returncode"] == 0
            and receipt.get("schema_valid") is True,
            f"{label}: unsuccessful or schema-invalid receipt",
        )
        packet = packets[packet_id]
        require(receipt.get("packet_sha256") == packet.sha256, f"{label}: packet SHA-256 mismatch")
        rows = receipt.get("reviews")
        require(isinstance(rows, list) and all(isinstance(row, dict) for row in rows),
                f"{label}: missing or invalid review rows")
        require(tuple(row.get("audit_id") for row in rows) == packet.audit_ids,
                f"{label}: missing, repeated, unexpected, or out-of-order review IDs")
        require(all(row.get("verdict") in VERDICTS for row in rows), f"{label}: invalid verdict")
        reviews[seat].update((row["audit_id"], row["verdict"]) for row in rows)
        seen.add(identity)
        runs.add(run_id)

    missing = expected - seen
    require(not missing, f"missing packet receipts ({len(missing)}/{len(expected)})")
    result = {verdict: [] for verdict in VERDICTS}
    for packet_id in PACKET_IDS:
        for audit_id in packets[packet_id].audit_ids:
            merged = max((reviews[seat][audit_id] for seat in SEAT_PINS), key=VERDICTS.index)
            result[merged].append(audit_id)
    return result


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True).stdout


def audit_commit(revision):
    commit = git("rev-parse", "--verify", "--end-of-options", f"{revision}^{{commit}}").decode().strip()
    manifest = git("show", f"{commit}:{MANIFEST}")
    schema = git("show", f"{commit}:{SCHEMA}")
    for path, current in ((MANIFEST, manifest), (SCHEMA, schema)):
        require(digest(current) == digest(git("show", f"{FREEZE}:{path}")),
                f"{Path(path).name}: SHA-256 differs from freeze")
    packet_paths = {name: f"{DATA}/packets/{name}.json" for name in PACKET_IDS}
    tree_paths = git("ls-tree", "-r", "--name-only", commit, "--", f"{DATA}/packets/")
    require(set(tree_paths.decode().splitlines()) == set(packet_paths.values()), "packet tree mismatch")
    result = check_packets(manifest, {name: git("show", f"{commit}:{path}")
                                      for name, path in packet_paths.items()})
    return {"commit": commit, "freeze": FREEZE, "schema_sha256": digest(schema), **result}


def main():
    parser = argparse.ArgumentParser(description="Verify frozen Rule 43 packet hashes and counts.")
    parser.add_argument("--revision", default="HEAD", help="local commit to verify (default: HEAD)")
    args = parser.parse_args()
    try:
        summary = audit_commit(args.revision)
    except (ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Packet verification failed: {exc}\n")
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
