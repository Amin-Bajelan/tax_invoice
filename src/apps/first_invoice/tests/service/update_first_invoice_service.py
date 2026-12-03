# src/apps/first_invoice/tests/test_update_first_invoice_service.py

from django.test import TestCase
from uuid import uuid4

from src.apps.first_invoice.models import FirstInvoice
from src.apps.first_invoice.services.update_first_invoice import update_first_invoice_service
from src.utils.fakers import (
    FirstInvoiceFactory,
    CompanyFactory,
    BuyerFactory
)


class TestUpdateFirstInvoiceService(TestCase):

    def test_update_first_invoice_service_success(self):
        invoice = FirstInvoiceFactory()
        new_buyer = BuyerFactory()
        
        data = {
            "buyer": str(new_buyer.id),
            "invoice_number": "INV-UPDATED-001",
            "total_amount": "2000.00",
            "status": "sent",
        }
        
        updated, invoice_data, errors = update_first_invoice_service(id=invoice.id, data=data)
        
        self.assertTrue(updated)
        self.assertEqual(invoice_data['invoice_number'], "INV-UPDATED-001")
        self.assertEqual(invoice_data['total_amount'], "2000.00")
        self.assertEqual(invoice_data['status'], "sent")
        self.assertEqual(errors, {})

    def test_update_first_invoice_service_partial_update(self):
        invoice = FirstInvoiceFactory(status="draft")
        
        data = {"status": "accepted"}
        
        updated, invoice_data, errors = update_first_invoice_service(id=invoice.id, data=data)
        
        self.assertTrue(updated)
        self.assertEqual(invoice_data['status'], "accepted")

    def test_update_first_invoice_service_with_string_uuid(self):
        invoice = FirstInvoiceFactory()
        
        data = {"invoice_number": "INV-UPDATED-002"}
        
        updated, invoice_data, errors = update_first_invoice_service(id=str(invoice.id), data=data)
        
        self.assertTrue(updated)
        self.assertEqual(invoice_data['invoice_number'], "INV-UPDATED-002")

    def test_update_first_invoice_service_not_found(self):
        data = {"status": "sent"}
        
        with self.assertRaises(Exception):
            update_first_invoice_service(id=uuid4(), data=data)

    def test_update_first_invoice_service_invalid_uuid(self):
        data = {"status": "sent"}
        
        with self.assertRaises(Exception):
            update_first_invoice_service(id="invalid-uuid", data=data)

    def test_update_first_invoice_service_invalid_buyer(self):
        invoice = FirstInvoiceFactory()
        
        data = {"buyer": "invalid-uuid"}
        
        updated, invoice_data, errors = update_first_invoice_service(id=invoice.id, data=data)
        
        self.assertFalse(updated)
        self.assertIn('buyer', errors['errors'])

    def test_update_first_invoice_service_duplicate_invoice_number(self):
        invoice1 = FirstInvoiceFactory(invoice_number="INV-001")
        invoice2 = FirstInvoiceFactory(invoice_number="INV-002")
        
        data = {"invoice_number": "INV-001"}
        
        updated, invoice_data, errors = update_first_invoice_service(id=invoice2.id, data=data)
        
        self.assertFalse(updated)
        self.assertIn('invoice_number', errors['errors'])

    def test_update_first_invoice_service_same_invoice_number_no_error(self):
        invoice = FirstInvoiceFactory(invoice_number="INV-001")
        
        data = {
            "invoice_number": "INV-001",
            "status": "sent",
        }
        
        updated, invoice_data, errors = update_first_invoice_service(id=invoice.id, data=data)
        
        self.assertTrue(updated)
        self.assertEqual(invoice_data['invoice_number'], "INV-001")
        self.assertEqual(invoice_data['status'], "sent")

    def test_update_first_invoice_service_deactivate_invoice(self):
        invoice = FirstInvoiceFactory(is_active=True)
        
        data = {"is_active": False}
        
        updated, invoice_data, errors = update_first_invoice_service(id=invoice.id, data=data)
        
        self.assertTrue(updated)
        self.assertFalse(invoice_data['is_active'])