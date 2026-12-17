"""GrainGate delivery registration domain.

Business validation and record creation are kept separate from cloud persistence.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from typing import Any
from uuid import uuid4

ALLOWED_GRAINS = {"maize", "groundnut", "rice", "sorghum"}
MAX_QUANTITY_KG = Decimal("1000000")
MAX_MOISTURE_PERCENT = Decimal("100")


class ValidationError(ValueError):
    """Raised when a delivery submission violates business rules."""


@dataclass(frozen=True)
class Delivery:
    delivery_id: str
    supplier_id: str
    collection_centre_id: str
    grain_type: str
    quantity_kg: str
    moisture_percent: str
    received_at: str
    status: str = "RECEIVED"

    def to_item(self) -> dict[str, str]:
        """Return a DynamoDB-friendly item using string attributes."""
        return asdict(self)


def _required_text(value: Any, field: str, max_length: int = 100) -> str:
    if not isinstance(value, str):
        raise ValidationError(f"{field} must be text.")
    cleaned = value.strip()
    if not cleaned:
        raise ValidationError(f"{field} is required.")
    if len(cleaned) > max_length:
        raise ValidationError(f"{field} must be {max_length} characters or fewer.")
    return cleaned


def _positive_decimal(value: Any, field: str, maximum: Decimal) -> Decimal:
    try:
        number = Decimal(str(value))
    except (InvalidOperation, ValueError):
        raise ValidationError(f"{field} must be a valid number.") from None
    if not number.is_finite():
        raise ValidationError(f"{field} must be a finite number.")
    if number <= 0:
        raise ValidationError(f"{field} must be greater than zero.")
    if number > maximum:
        raise ValidationError(f"{field} must not exceed {maximum}.")
    return number


def register_delivery(payload: dict[str, Any]) -> Delivery:
    """Validate a submission and create a new immutable delivery record."""
    if not isinstance(payload, dict):
        raise ValidationError("Request body must be a JSON object.")

    supplier_id = _required_text(payload.get("supplier_id"), "supplier_id", 64)
    centre_id = _required_text(payload.get("collection_centre_id"), "collection_centre_id", 64)
    grain_type = _required_text(payload.get("grain_type"), "grain_type", 30).lower()
    if grain_type not in ALLOWED_GRAINS:
        allowed = ", ".join(sorted(ALLOWED_GRAINS))
        raise ValidationError(f"grain_type must be one of: {allowed}.")

    quantity = _positive_decimal(payload.get("quantity_kg"), "quantity_kg", MAX_QUANTITY_KG)
    moisture = _positive_decimal(payload.get("moisture_percent"), "moisture_percent", MAX_MOISTURE_PERCENT)

    return Delivery(
        delivery_id=f"DLY-{uuid4().hex[:12].upper()}",
        supplier_id=supplier_id,
        collection_centre_id=centre_id,
        grain_type=grain_type,
        quantity_kg=format(quantity.normalize(), "f"),
        moisture_percent=format(moisture.normalize(), "f"),
        received_at=datetime.now(timezone.utc).isoformat(),
    )
