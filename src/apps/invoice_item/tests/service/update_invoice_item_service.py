# src/apps/invoice_item/tests/test_update_services.py

from django.test import TestCase
from uuid import uuid4

from src.apps.invoice_item.models import InvoiceItem
from src.apps.invoice_item.services.update_invoice_item_service import update_invoice_item_service
from src.utils.fakers import InvoiceItemFactory


class TestUpdateInvoiceItemServices(TestCase):

    def test_update_invoice_item_service_success(self):
        item = InvoiceItemFactory(description="Old Description", quantity="5.00")
        
        data = {
            "description": "New Description",
            "quantity": "10.00",
            "total_price": "1000.00",
        }
        
        updated, item_data, errors = update_invoice_item_service(item_id=item.id, data=data)
        
        self.assertTrue(updated)
        self.assertEqual(item_data['description'], "New Description")
        self.assertEqual(item_data['quantity'], "10.00")
        self.assertEqual(item_data['total_price'], "1000.00")
        self.assertEqual(errors, {})

    def test_update_invoice_item_service_partial_update(self):
        item = InvoiceItemFactory(description="Original Description")
        
        data = {"description": "Updated Description Only"}
        
        updated, item_data, errors = update_invoice_item_service(item_id=item.id, data=data)
        
        self.assertTrue(updated)
        self.assertEqual(item_data['description'], "Updated Description Only")

    def test_update_invoice_item_service_not_found(self):
        data = {"description": "New Description"}
        
        updated, item_data, errors = update_invoice_item_service(item_id=uuid4(), data=data)
        
        self.assertFalse(updated)
        self.assertIn('error_types', errors)

    def test_update_invoice_item_service_invalid_uuid(self):
        data = {"description": "New Description"}
        
        updated, item_data, errors = update_invoice_item_service(item_id="invalid-uuid", data=data)
        
        self.assertFalse(updated)
        self.assertIn('error_types', errors)

    def test_update_invoice_item_service_invalid_quantity(self):
        item = InvoiceItemFactory()
        
        data = {"quantity": "-5.00"}  # Negative quantity
        
        updated, item_data, errors = update_invoice_item_service(item_id=item.id, data=data)
        
        self.assertFalse(updated)
        self.assertIn('quantity', errors['errors'])

    def test_update_invoice_item_service_invalid_total_price(self):
        item = InvoiceItemFactory()
        
        data = {"total_price": "-100.00"}  # Negative total price
        
        updated, item_data, errors = update_invoice_item_service(item_id=item.id, data=data)
        
        self.assertFalse(updated)
        self.assertIn('total_price', errors['errors'])