from datetime import date
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator


class BankMovementContract(BaseModel):
    """Contrato de movimiento bancario (Gate 0) para el esquema ingestion."""

    bank_account_number: str = Field(min_length=1)
    movement_date: date
    reference: str = Field(min_length=1)
    description: str = Field(min_length=1)
    amount: Decimal = Field(max_digits=18, decimal_places=2)
    currency: str = Field(min_length=3, max_length=3)
    erp_statement_line_id: str | None = None
    movement_type: Literal["credit", "debit"]

    @field_validator("currency")
    @classmethod
    def normalize_currency(cls, value: str) -> str:
        return value.strip().upper()

    @model_validator(mode="after")
    def validate_sign_convention(self) -> "BankMovementContract":
        if self.movement_type == "debit" and self.amount >= 0:
            raise ValueError("Un cargo (debit) debe tener monto negativo")
        if self.movement_type == "credit" and self.amount <= 0:
            raise ValueError("Un abono (credit) debe tener monto positivo")
        return self
