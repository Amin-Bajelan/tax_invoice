# src/apps/invoice_item/tests/test_create_services.py

from django.test import TestCase

from src.apps.invoice_item.models import InvoiceItem
from src.apps.invoice_item.services import create_invoice_item_service
from src.utils.fakers import FirstInvoiceFactory, SecondInvoiceFactory


class TestCreateInvoiceItemServices(TestCase):

    def test_create_invoice_item_service_with_first_invoice_success(self):
        first_invoice = FirstInvoiceFactory()
        
        data = {
            "first_invoice": str(first_invoice.id),
            "description": "Test Item",
            "quantity": "5.00",
            "unit": "pcs",
            "unit_price": "100.00",
            "total_price": "500.00",
        }
        
        created, item_data, errors = create_invoice_item_service(data=data)
        
        self.assertTrue(created)
        self.assertEqual(item_data['description'], "Test Item")
        self.assertEqual(item_data['quantity'], "5.00")
        self.assertEqual(item_data['total_price'], "500.00")
        self.assertEqual(errors, {})

    def test_create_invoice_item_service_with_second_invoice_success(self):
        second_invoice = SecondInvoiceFactory()
        
        data = {
            "second_invoice": str(second_invoice.id),
            "description": "Test Item",
            "quantity": "3.00",
            "unit": "pcs",
            "unit_price": "200.00",
            "total_price": "600.00",
        }
        
        created, item_data, errors = create_invoice_item_service(data=data)
        
        self.assertTrue(created)
        self.assertEqual(item_data['description'], "Test Item")
        self.assertEqual(item_data['total_price'], "600.00")

    def test_create_invoice_item_service_missing_required_fields(self):
        data = {
            "description": "Test Item",
        }
        
        created, item_data, errors = create_invoice_item_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('quantity', errors['errors'])

    def test_create_invoice_item_service_both_invoices_provided(self):
        first_invoice = FirstInvoiceFactory()
        second_invoice = SecondInvoiceFactory()
        
        data = {
            "first_invoice": str(first_invoice.id),
            "second_invoice": str(second_invoice.id),
            "description": "Test Item",
            "quantity": "5.00",
            "unit": "pcs",
            "unit_price": "100.00",
            "total_price": "500.00",
        }
        
        created, item_data, errors = create_invoice_item_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('non_field_errors', errors['errors'])

    def test_create_invoice_item_service_no_invoice_provided(self):
        data = {
            "description": "Test Item",
            "quantity": "5.00",
            "unit": "pcs",
            "unit_price": "100.00",
            "total_price": "500.00",
        }
        
        created, item_data, errors = create_invoice_item_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('non_field_errors', errors['errors'])

    def test_create_invoice_item_service_invalid_first_invoice(self):
        data = {
            "first_invoice": "invalid-uuid",
            "description": "Test Item",
            "quantity": "5.00",
            "unit": "pcs",
            "unit_price": "100.00",
            "total_price": "500.00",
        }
        
        created, item_data, errors = create_invoice_item_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('first_invoice', errors['errors'])