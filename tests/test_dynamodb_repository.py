import unittest
from unittest.mock import patch
from application.delivery import register_delivery
from application.dynamodb_repository import get_delivery, save_delivery

class FakeTable:
    def __init__(self): self.items = {}
    def put_item(self, Item, ConditionExpression):
        self.items[Item["delivery_id"]] = Item
    def get_item(self, Key, ConsistentRead):
        item = self.items.get(Key["delivery_id"])
        return {"Item": item} if item else {}

class FakeClientError(Exception):
    def __init__(self, code):
        self.response = {"Error": {"Code": code}}

class DynamoDBRepositoryTests(unittest.TestCase):
    def setUp(self):
        self.delivery = register_delivery({
            "supplier_id": "SUP-1001", "collection_centre_id": "CC-LOH-01",
            "grain_type": "rice", "quantity_kg": "500", "moisture_percent": "11",
        })
        self.table = FakeTable()

    @patch("application.dynamodb_repository._table")
    def test_saves_delivery_with_conditional_write(self, table_factory):
        table_factory.return_value = (self.table, FakeClientError)
        save_delivery(self.delivery, endpoint_url="http://localhost:4566")
        self.assertIn(self.delivery.delivery_id, self.table.items)

    @patch("application.dynamodb_repository._table")
    def test_reads_existing_delivery(self, table_factory):
        table_factory.return_value = (self.table, FakeClientError)
        self.table.items[self.delivery.delivery_id] = self.delivery.to_item()
        result = get_delivery(self.delivery.delivery_id, endpoint_url="http://localhost:4566")
        self.assertEqual(result["supplier_id"], "SUP-1001")

    @patch("application.dynamodb_repository._table")
    def test_returns_none_for_missing_delivery(self, table_factory):
        table_factory.return_value = (self.table, FakeClientError)
        self.assertIsNone(get_delivery("DLY-NOT-FOUND", endpoint_url="http://localhost:4566"))

if __name__ == "__main__":
    unittest.main()
