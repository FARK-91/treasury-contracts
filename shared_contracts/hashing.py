from datetime import date
from decimal import Decimal
import hashlib


def compute_dedup_hash(
    bank_account_number: str,
    movement_date: date,
    reference: str,
    amount: Decimal,
    currency: str,
) -> str:
    """Calcula un hash SHA-256 determinístico para deduplicación de movimientos."""
    normalized_amount = f"{Decimal(amount):.2f}"
    payload = "|".join(
        [
            bank_account_number.strip(),
            movement_date.isoformat(),
            reference.strip(),
            normalized_amount,
            currency.strip().upper(),
        ]
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()
