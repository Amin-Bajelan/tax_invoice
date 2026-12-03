# src/apps/second_invoice/tests/test_update_second_invoice_service.py

from django.test import TestCase
from uuid import uuid4

from src.apps.second_invoice.models import SecondInvoice
from src.apps.second_invoice.services.update_second_invoice_service import update_second_invoice_service
from src.utils.fakers import (
    SecondInvoiceFactory,
    CompanyFactory,
    BuyerFactory
)


class TestUpdateSecondInvoiceService(TestCase):

    def test_update_second_invoice_service_success(self):
        invoice = SecondInvoiceFactory()
        new_buyer = BuyerFactory()
        
        data = {
            "buyer": str(new_buyer.id),
            "invoice_number": "INV-UPDATED-001",
            "total_amount": "2000.00",
            "status": "sent",
        }
        
        updated, invoice_data, errors = update_second_invoice_service(invoice_id=invoice.id, data=data)
        
        self.assertTrue(updated)
        self.assertEqual(invoice_data['invoice_number'], "INV-UPDATED-001")
        self.assertEqual(invoice_data['total_amount'], "2000.00")
        self.assertEqual(invoice_data['status'], "sent")
        self.assertEqual(errors, {})

    def test_update_second_invoice_service_partial_update(self):
        invoice = SecondInvoiceFactory(status="draft")
        
        data = {"status": "accepted"}
        
        updated, invoice_data, errors = update_second_invoice_service(invoice_id=invoice.id, data=data)
        
        self.assertTrue(updated)
        self.assertEqual(invoice_data['status'], "accepted")

    def test_update_second_invoice_service_not_found(self):
        data = {"status": "sent"}
        
        updated, invoice_data, errors = update_second_invoice_service(invoice_id=uuid4(), data=data)
        
        self.assertFalse(updated)
        self.assertIn('error_types', errors)

    def test_update_second_invoice_service_invalid_uuid(self):
        data = {"status": "sent"}
        
        updated, invoice_data, errors = update_second_invoice_service(invoice_id="invalid-uuid", data=data)
        
        self.assertFalse(updated)
        self.assertIn('error_types', errors)

    def test_update_second_invoice_service_invalid_buyer(self):
        invoice = SecondInvoiceFactory()
        
        data = {"buyer": "invalid-uuid"}
        
        updated, invoice_data, errors = update_second_invoice_service(invoice_id=invoice.id, data=data)
        
        self.assertFalse(updated)
        self.assertIn('buyer', errors['errors'])

    def test_update_second_invoice_service_duplicate_invoice_number(self):
        invoice1 = SecondInvoiceFactory(invoice_number="INV-001")
        invoice2 = SecondInvoiceFactory(invoice_number="INV-002")
        
        data = {"invoice_number": "INV-001"}
        
        updated, invoice_data, errors = update_second_invoice_service(invoice_id=invoice2.id, data=data)
        
        self.assertFalse(updated)
        self.assertIn('invoice_number', errors['errors'])

    def test_update_second_invoice_service_same_invoice_number_no_error(self):
        invoice = SecondInvoiceFactory(invoice_number="INV-001")
        
        data = {
            "invoice_number": "INV-001",
            "status": "sent",
        }
        
        updated, invoice_data, errors = update_second_invoice_service(invoice_id=invoice.id, data=data)
        
        self.assertTrue(updated)
        self.assertEqual(invoice_data['invoice_number'], "INV-001")
        self.assertEqual(invoice_data['status'], "sent")

    def test_update_second_invoice_service_deactivate_invoice(self):
        invoice = SecondInvoiceFactory(is_active=True)
        
        data = {"is_active": False}
        
        updated, invoice_data, errors = update_second_invoice_service(invoice_id=invoice.id, data=data)
        
        self.assertTrue(updated)
        self.assertFalse(invoice_data['is_active'])