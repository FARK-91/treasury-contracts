import unittest
from datetime import date
from decimal import Decimal

from shared_contracts.hashing import compute_dedup_hash


class TestComputeDedupHash(unittest.TestCase):
    def test_same_inputs_produce_same_hash_and_differences_change_it(self) -> None:
        base = compute_dedup_hash(
            bank_account_number="0134-0001-01-0001234567",
            movement_date=date(2026, 12, 1),
            reference="REF-001",
            amount=Decimal("1250.50"),
            currency="VES",
        )
        same = compute_dedup_hash(
            bank_account_number="0134-0001-01-0001234567",
            movement_date=date(2026, 12, 1),
            reference="REF-001",
            amount=Decimal("1250.50"),
            currency="VES",
        )
        diff_ref = compute_dedup_hash(
            bank_account_number="0134-0001-01-0001234567",
            movement_date=date(2026, 12, 1),
            reference="REF-002",
            amount=Decimal("1250.50"),
            currency="VES",
        )
        diff_amount = compute_dedup_hash(
            bank_account_number="0134-0001-01-0001234567",
            movement_date=date(2026, 12, 1),
            reference="REF-001",
            amount=Decimal("1250.51"),
            currency="VES",
        )

        diff_occurrence = compute_dedup_hash(
            bank_account_number="0134-0001-01-0001234567",
            movement_date=date(2026, 12, 1),
            reference="REF-001",
            amount=Decimal("1250.50"),
            currency="VES",
            occurrence_index=1,
        )

        self.assertIsInstance(base, str)
        self.assertEqual(len(base), 64)
        self.assertEqual(base, same)
        self.assertNotEqual(base, diff_ref)
        self.assertNotEqual(base, diff_amount)
        self.assertNotEqual(base, diff_occurrence)


if __name__ == "__main__":
    unittest.main()
