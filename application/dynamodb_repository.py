"""DynamoDB persistence adapter for GrainGate deliveries."""
from __future__ import annotations
from typing import Any
from application.delivery import Delivery

class DeliveryAlreadyExistsError(RuntimeError):
    """Raised when a delivery ID already exists."""

def _table(table_name: str, endpoint_url: str | None = None):
    try:
        import boto3
        from botocore.exceptions import ClientError
    except ImportError as exc:
        raise RuntimeError("Install DynamoDB support with: python -m pip install boto3") from exc
    resource = boto3.resource(
        "dynamodb", endpoint_url=endpoint_url, region_name="us-east-1",
        aws_access_key_id="test" if endpoint_url else None,
        aws_secret_access_key="test" if endpoint_url else None,
    )
    return resource.Table(table_name), ClientError

def save_delivery(delivery: Delivery, table_name: str = "GrainGateDeliveries",
                  endpoint_url: str | None = None) -> None:
    """Insert without silently overwriting an existing delivery ID."""
    table, client_error = _table(table_name, endpoint_url)
    try:
        table.put_item(Item=delivery.to_item(),
                       ConditionExpression="attribute_not_exists(delivery_id)")
    except client_error as exc:
        if exc.response.get("Error", {}).get("Code") == "ConditionalCheckFailedException":
            raise DeliveryAlreadyExistsError(delivery.delivery_id) from exc
        raise

def get_delivery(delivery_id: str, table_name: str = "GrainGateDeliveries",
                 endpoint_url: str | None = None) -> dict[str, Any] | None:
    """Fetch one delivery by partition key."""
    table, _ = _table(table_name, endpoint_url)
    response = table.get_item(Key={"delivery_id": delivery_id}, ConsistentRead=True)
    return response.get("Item")
