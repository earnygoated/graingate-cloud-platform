"""Create the GrainGate table, save a sample delivery, and read it back."""
from __future__ import annotations
import os
import sys
from pathlib import Path

# Make the repository root importable when this file is run directly.
PROJECT_ROOT = str(Path(__file__).resolve().parents[1])
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import boto3
from botocore.exceptions import ClientError
from application.delivery import register_delivery
from application.dynamodb_repository import get_delivery, save_delivery

ENDPOINT = os.getenv("GRAINGATE_DYNAMODB_ENDPOINT", "http://localhost:4566")
TABLE_NAME = "GrainGateDeliveries"

def ensure_table() -> None:
    dynamodb = boto3.resource(
        "dynamodb", endpoint_url=ENDPOINT, region_name="us-east-1",
        aws_access_key_id="test", aws_secret_access_key="test",
    )
    existing = dynamodb.meta.client.list_tables().get("TableNames", [])
    if TABLE_NAME not in existing:
        print(f"Creating {TABLE_NAME}...")
        dynamodb.create_table(
            TableName=TABLE_NAME,
            KeySchema=[{"AttributeName": "delivery_id", "KeyType": "HASH"}],
            AttributeDefinitions=[{"AttributeName": "delivery_id", "AttributeType": "S"}],
            BillingMode="PAY_PER_REQUEST",
        )
    table = dynamodb.Table(TABLE_NAME)
    table.wait_until_exists()
    print(f"Table status: {table.table_status}")

def main() -> int:
    try:
        ensure_table()
        delivery = register_delivery({
            "supplier_id": "SUP-1001", "collection_centre_id": "CC-LOH-01",
            "grain_type": "maize", "quantity_kg": "1250.50", "moisture_percent": "12.5",
        })
        save_delivery(delivery, TABLE_NAME, ENDPOINT)
        stored = get_delivery(delivery.delivery_id, TABLE_NAME, ENDPOINT)
        if not stored:
            raise RuntimeError("DynamoDB read-back returned no item.")
        print("\nSUCCESS: delivery saved and read back from DynamoDB")
        print(f"Delivery ID : {stored['delivery_id']}")
        print(f"Supplier    : {stored['supplier_id']}")
        print(f"Grain       : {stored['grain_type']}")
        print(f"Quantity kg : {stored['quantity_kg']}")
        print(f"Status      : {stored['status']}")
        return 0
    except (ClientError, RuntimeError, OSError) as exc:
        print(f"LAB FAILED: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
