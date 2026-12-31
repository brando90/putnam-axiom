"""Exercise packet and merge checks with invented IDs and normalized receipts."""

from itertools import product
import json
import unittest

from verify_rule43_offline import PacketSpec, check_packets, digest, merge_receipts


PACKET_SIZES = {
    "orig_b1": 10, "orig_b2": 9, "orig_b3": 9, "orig_b4": 14,
    "var_b1": 24, "var_b2": 23, "var_b3": 23, "var_b4": 23,
}
A = "ACCEPT"
C = "ACCEPT_WITH_CONVENTION_CAVEAT"
R0 = "REJECT_K0_ALREADY_CORRECT"
R1 = "REJECT_K1_WRONG_OR_INCOMPLETE"
PINS = {"astra_ultra": ("gpt-6-astra", "ultra"), "fable51_max": ("claude-fable-5-1", "max")}


def encode(value):
    return json.dumps(value).encode("utf-8")


def packet_fixture():
    manifest = {"total_audit_items": 135, "items": [], "packets": {}}
    packets = {}
    for name, size in PACKET_SIZES.items():
        split = name.split("_")[0]
        items = [
            {
                "audit_id": f"synthetic-{name}-{n:02}",
                "key_set": "K2" if name == "orig_b4" and n >= 9 else "K1",
                "split": split,
            }
            for n in range(size)
        ]
        audit_ids = [item["audit_id"] for item in items]
        packets[name] = encode({"packet_id": name, "n_items": size, "audit_ids": audit_ids, "items": items})
        manifest["items"].extend(items)
        manifest["packets"][name] = {"sha256": digest(packets[name]), "n_items": size, "audit_ids": audit_ids}
    return manifest, packets


class PacketChecks(unittest.TestCase):
    def setUp(self):
        self.manifest, self.packets = packet_fixture()

    def check(self):
        return check_packets(encode(self.manifest), self.packets)

    def test_complete_packet_set(self):
        result = self.check()
        self.assertEqual(result["packet_count"], 8)
        self.assertEqual(result["item_count"], 135)
        self.assertEqual(result["item_counts"], {"K1_orig": 37, "K1_var": 93, "K2_orig": 5})
        self.assertEqual({name: row["items"] for name, row in result["packets"].items()}, PACKET_SIZES)
        self.assertNotIn("synthetic-", json.dumps(result))

    def test_missing_or_extra_packet(self):
        self.packets["extra"] = self.packets.pop("orig_b4")
        with self.assertRaisesRegex(ValueError, "packet set mismatch"):
            self.check()

    def test_changed_packet_bytes(self):
        self.packets["orig_b4"] += b"\n"
        with self.assertRaisesRegex(ValueError, "packet SHA-256 mismatch"):
            self.check()

    def test_declared_count_drift(self):
        self.manifest["packets"]["orig_b4"]["n_items"] -= 1
        with self.assertRaisesRegex(ValueError, "item count mismatch"):
            self.check()

    def test_cross_packet_duplicate_at_same_total(self):
        # Keep the byte hashes and local rosters consistent and replace one global ID.
        name = "orig_b2"
        repeated = self.manifest["packets"]["orig_b1"]["audit_ids"][0]
        packet = json.loads(self.packets[name])
        packet["audit_ids"][0] = packet["items"][0]["audit_id"] = repeated
        self.packets[name] = encode(packet)
        self.manifest["packets"][name].update(sha256=digest(self.packets[name]), audit_ids=packet["audit_ids"])
        with self.assertRaisesRegex(ValueError, "does not partition"):
            self.check()


class MergeChecks(unittest.TestCase):
    def setUp(self):
        manifest, _ = packet_fixture()
        self.packets = {
            name: PacketSpec(value["sha256"], tuple(value["audit_ids"]))
            for name, value in manifest["packets"].items()
        }
        self.receipts = [
            {
                "seat": seat,
                "packet_id": name,
                "packet_sha256": spec.sha256,
                "run_id": f"synthetic-run-{seat}-{name}",
                "verified_model": PINS[seat][0],
                "verified_effort": PINS[seat][1],
                "returncode": 0,
                "schema_valid": True,
                "reviews": [{"audit_id": audit_id, "verdict": A} for audit_id in spec.audit_ids],
            }
            for seat, (name, spec) in product(PINS, self.packets.items())
        ]

    def assert_rejected(self, reason):
        with self.assertRaisesRegex(ValueError, reason):
            merge_receipts(self.packets, self.receipts)

    def test_all_verdict_pairs_on_full_roster(self):
        # Rows are Seat A's verdicts, columns Seat B's, in the order A, C, R0, R1.
        hand_checked = ((A, C, R0, R1), (C, C, R0, R1), (R0, R0, R0, R1), (R1, R1, R1, R1))
        verdicts = (A, C, R0, R1)
        expected = {verdict: [] for verdict in verdicts}
        a_rows = [row for receipt in self.receipts[:8] for row in receipt["reviews"]]
        b_rows = [row for receipt in self.receipts[8:] for row in receipt["reviews"]]
        for n, (a_row, b_row) in enumerate(zip(a_rows, b_rows, strict=True)):
            row, column = divmod(n % 16, 4)
            a_row["verdict"], b_row["verdict"] = verdicts[row], verdicts[column]
            expected[hand_checked[row][column]].append(a_row["audit_id"])
        merged = merge_receipts(self.packets, list(reversed(self.receipts)))
        self.assertEqual(merged, expected)
        self.assertEqual([len(merged[v]) for v in verdicts], [9, 27, 42, 57])
        self.assertTrue(set(merged[A]).isdisjoint(merged[C]))

    def test_missing_second_seat(self):
        del self.receipts[8:]
        self.assert_rejected(r"missing packet receipts \(8/16\)")

    def test_missing_one_receipt(self):
        self.receipts.pop()
        self.assert_rejected(r"missing packet receipts \(1/16\)")

    def test_duplicate_receipt_at_expected_count(self):
        self.receipts[-1] = self.receipts[-2]
        self.assert_rejected("duplicate packet receipt")

    def test_reused_run_across_packets(self):
        self.receipts[-1]["run_id"] = self.receipts[-2]["run_id"]
        self.assert_rejected("duplicate run ID")

    def test_wrong_model_for_each_seat(self):
        for index in (0, -1):
            with self.subTest(receipt=index):
                original = self.receipts[index]["verified_model"]
                self.receipts[index]["verified_model"] = "claude-opus-5-5"
                self.assert_rejected("wrong or unverified model or thinking effort")
                self.receipts[index]["verified_model"] = original

    def test_requested_effort_is_insufficient(self):
        receipt = self.receipts[-1]
        receipt["requested_effort"] = receipt.pop("verified_effort")
        self.assert_rejected("wrong or unverified model or thinking effort")

    def test_wrong_effort(self):
        self.receipts[-1]["verified_effort"] = "high"
        self.assert_rejected("wrong or unverified model or thinking effort")

    def test_wrong_packet_hash(self):
        self.receipts[-1]["packet_sha256"] = self.receipts[-2]["packet_sha256"]
        self.assert_rejected("packet SHA-256 mismatch")

    def test_unsuccessful_or_schema_invalid(self):
        for field, value in (("returncode", 1), ("schema_valid", False)):
            with self.subTest(field=field):
                original = self.receipts[-1][field]
                self.receipts[-1][field] = value
                self.assert_rejected("unsuccessful or schema-invalid receipt")
                self.receipts[-1][field] = original

    def test_missing_review(self):
        self.receipts[-1]["reviews"].pop()
        self.assert_rejected("missing, repeated, unexpected, or out-of-order review IDs")

    def test_duplicate_review_at_expected_count(self):
        rows = self.receipts[-1]["reviews"]
        rows[0] = rows[1]
        self.assert_rejected("missing, repeated, unexpected, or out-of-order review IDs")

    def test_unknown_review_at_expected_count(self):
        self.receipts[-1]["reviews"][0]["audit_id"] = "synthetic-unexpected"
        self.assert_rejected("missing, repeated, unexpected, or out-of-order review IDs")

    def test_unknown_verdict(self):
        self.receipts[-1]["reviews"][0]["verdict"] = "PENDING"
        self.assert_rejected("invalid verdict")


if __name__ == "__main__":
    unittest.main()
