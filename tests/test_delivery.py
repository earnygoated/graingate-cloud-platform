import unittest

from application.delivery import ValidationError, register_delivery

VALID_PAYLOAD = {
    "supplier_id": "SUP-1001",
    "collection_centre_id": "CC-LOH-01",
    "grain_type": "Maize",
    "quantity_kg": "1250.50",
    "moisture_percent": "12.5",
}


class DeliveryRegistrationTests(unittest.TestCase):
    def test_registers_valid_delivery(self):
        delivery = register_delivery(VALID_PAYLOAD)
        self.assertTrue(delivery.delivery_id.startswith("DLY-"))
        self.assertEqual(delivery.supplier_id, "SUP-1001")
        self.assertEqual(delivery.collection_centre_id, "CC-LOH-01")
        self.assertEqual(delivery.grain_type, "maize")
        self.assertEqual(delivery.quantity_kg, "1250.5")
        self.assertEqual(delivery.moisture_percent, "12.5")
        self.assertEqual(delivery.status, "RECEIVED")
        self.assertIn("+00:00", delivery.received_at)

    def test_each_delivery_gets_a_unique_id(self):
        self.assertNotEqual(register_delivery(VALID_PAYLOAD).delivery_id,
                            register_delivery(VALID_PAYLOAD).delivery_id)

    def test_rejects_missing_supplier(self):
        with self.assertRaisesRegex(ValidationError, "supplier_id is required"):
            register_delivery({**VALID_PAYLOAD, "supplier_id": " "})

    def test_rejects_unsupported_grain(self):
        with self.assertRaisesRegex(ValidationError, "grain_type must be one of"):
            register_delivery({**VALID_PAYLOAD, "grain_type": "barley"})

    def test_rejects_zero_or_negative_quantity(self):
        for quantity in ("0", "-5"):
            with self.subTest(quantity=quantity):
                with self.assertRaises(ValidationError):
                    register_delivery({**VALID_PAYLOAD, "quantity_kg": quantity})

    def test_rejects_non_numeric_moisture(self):
        with self.assertRaisesRegex(ValidationError, "moisture_percent must be a valid number"):
            register_delivery({**VALID_PAYLOAD, "moisture_percent": "wet"})

    def test_rejects_moisture_above_100_percent(self):
        with self.assertRaisesRegex(ValidationError, "must not exceed 100"):
            register_delivery({**VALID_PAYLOAD, "moisture_percent": "100.1"})

    def test_rejects_infinite_values(self):
        with self.assertRaisesRegex(ValidationError, "finite number"):
            register_delivery({**VALID_PAYLOAD, "quantity_kg": "Infinity"})

    def test_rejects_non_object_request(self):
        with self.assertRaisesRegex(ValidationError, "JSON object"):
            register_delivery([])


if __name__ == "__main__":
    unittest.main()
