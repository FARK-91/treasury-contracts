from datetime import date
from decimal import Decimal
import unittest

from pydantic import ValidationError

from shared_contracts.models import BankMovementContract


class TestBankMovementContract(unittest.TestCase):
    def test_valid_credit_and_debit_movements(self) -> None:
        credit = BankMovementContract(
            bank_account_number="0134-0001-01-0001234567",
            movement_date=date(2026, 12, 1),
            reference="REF-100",
            description="Abono cliente ABC",
            amount=Decimal("1500.75"),
            currency="VES",
            erp_statement_line_id=None,
            movement_type="credit",
        )
        debit = BankMovementContract(
            bank_account_number="0134-0001-01-0001234567",
            movement_date=date(2026, 12, 2),
            reference="REF-101",
            description="Pago proveedor XYZ",
            amount=Decimal("-250.00"),
            currency="USD",
            erp_statement_line_id="ODOO-STMT-42",
            movement_type="debit",
        )

        self.assertEqual(credit.amount, Decimal("1500.75"))
        self.assertEqual(debit.amount, Decimal("-250.00"))
        self.assertEqual(debit.erp_statement_line_id, "ODOO-STMT-42")

    def test_normalizes_currency_to_uppercase(self) -> None:
        movement = BankMovementContract(
            bank_account_number="0134-0001-01-0001234567",
            movement_date=date(2026, 12, 1),
            reference="REF-106",
            description="Moneda en minusculas",
            amount=Decimal("50.00"),
            currency="ves",
            movement_type="credit",
        )
        self.assertEqual(movement.currency, "VES")

    def test_rejects_more_than_two_decimals_or_overflow(self) -> None:
        with self.assertRaises(ValidationError):
            BankMovementContract(
                bank_account_number="0134-0001-01-0001234567",
                movement_date=date(2026, 12, 1),
                reference="REF-102",
                description="Monto con tres decimales",
                amount=Decimal("10.123"),
                currency="VES",
                movement_type="credit",
            )

        with self.assertRaises(ValidationError):
            BankMovementContract(
                bank_account_number="0134-0001-01-0001234567",
                movement_date=date(2026, 12, 1),
                reference="REF-103",
                description="Excede NUMERIC(18,2)",
                amount=Decimal("10000000000000000.00"),
                currency="VES",
                movement_type="credit",
            )

    def test_enforces_sign_convention(self) -> None:
        with self.assertRaises(ValidationError):
            BankMovementContract(
                bank_account_number="0134-0001-01-0001234567",
                movement_date=date(2026, 12, 1),
                reference="REF-104",
                description="Cargo con signo positivo invalido",
                amount=Decimal("100.00"),
                currency="VES",
                movement_type="debit",
            )

        with self.assertRaises(ValidationError):
            BankMovementContract(
                bank_account_number="0134-0001-01-0001234567",
                movement_date=date(2026, 12, 1),
                reference="REF-105",
                description="Abono con signo negativo invalido",
                amount=Decimal("-100.00"),
                currency="VES",
                movement_type="credit",
            )


if __name__ == "__main__":
    unittest.main()
