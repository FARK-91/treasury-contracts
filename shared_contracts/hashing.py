from datetime import date
from decimal import Decimal
import hashlib


def compute_dedup_hash(
    bank_account_number: str,
    movement_date: date,
    reference: str,
    amount: Decimal,
    currency: str,
    occurrence_index: int = 0,
) -> str:
    """Calcula un hash SHA-256 determinístico para deduplicación de movimientos.

    `occurrence_index` distingue movimientos legítimamente idénticos dentro del
    mismo extracto (por defecto 0).
    """
    normalized_amount = f"{Decimal(amount):.2f}"
    payload = "|".join(
        [
            bank_account_number.strip(),
            movement_date.isoformat(),
            reference.strip(),
            normalized_amount,
            currency.strip().upper(),
            str(occurrence_index),
        ]
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()
