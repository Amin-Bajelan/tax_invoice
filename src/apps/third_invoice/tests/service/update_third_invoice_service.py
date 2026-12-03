# src/apps/third_invoice/tests/test_update_third_invoice_service.py

from django.test import TestCase
from uuid import uuid4

from src.apps.third_invoice.models import ThirdInvoice
from src.apps.third_invoice.services.update_third_invoice_service import update_third_invoice_service
from src.utils.fakers import (
    ThirdInvoiceFactory,
    CompanyFactory
)


class TestUpdateThirdInvoiceService(TestCase):

    def test_update_third_invoice_service_success(self):
        invoice = ThirdInvoiceFactory()
        
        data = {
            "invoice_number": "INV-UPDATED-001",
            "total_amount": "2000.00",
            "status": "sent",
            "tracking_code": "TRACK-UPDATED-001",
        }
        
        updated, invoice_data, errors = update_third_invoice_service(id=invoice.id, data=data)
        
        self.assertTrue(updated)
        self.assertEqual(invoice_data['invoice_number'], "INV-UPDATED-001")
        self.assertEqual(invoice_data['total_amount'], "2000.00")
        self.assertEqual(invoice_data['status'], "sent")
        self.assertEqual(errors, {})

    def test_update_third_invoice_service_partial_update(self):
        invoice = ThirdInvoiceFactory(status="draft")
        
        data = {"status": "accepted"}
        
        updated, invoice_data, errors = update_third_invoice_service(id=invoice.id, data=data)
        
        self.assertTrue(updated)
        self.assertEqual(invoice_data['status'], "accepted")

    def test_update_third_invoice_service_with_string_uuid(self):
        invoice = ThirdInvoiceFactory()
        
        data = {"invoice_number": "INV-UPDATED-002"}
        
        updated, invoice_data, errors = update_third_invoice_service(id=str(invoice.id), data=data)
        
        self.assertTrue(updated)
        self.assertEqual(invoice_data['invoice_number'], "INV-UPDATED-002")

    def test_update_third_invoice_service_not_found(self):
        data = {"status": "sent"}
        
        with self.assertRaises(Exception):
            update_third_invoice_service(id=uuid4(), data=data)

    def test_update_third_invoice_service_invalid_uuid(self):
        data = {"status": "sent"}
        
        with self.assertRaises(Exception):
            update_third_invoice_service(id="invalid-uuid", data=data)

    def test_update_third_invoice_service_invalid_seller(self):
        invoice = ThirdInvoiceFactory()
        
        data = {"seller": "invalid-uuid"}
        
        updated, invoice_data, errors = update_third_invoice_service(id=invoice.id, data=data)
        
        self.assertFalse(updated)
        self.assertIn('seller', errors['errors'])

    def test_update_third_invoice_service_duplicate_invoice_number(self):
        invoice1 = ThirdInvoiceFactory(invoice_number="INV-001")
        invoice2 = ThirdInvoiceFactory(invoice_number="INV-002")
        
        data = {"invoice_number": "INV-001"}
        
        updated, invoice_data, errors = update_third_invoice_service(id=invoice2.id, data=data)
        
        self.assertFalse(updated)
        self.assertIn('invoice_number', errors['errors'])

    def test_update_third_invoice_service_same_invoice_number_no_error(self):
        invoice = ThirdInvoiceFactory(invoice_number="INV-001")
        
        data = {
            "invoice_number": "INV-001",
            "status": "sent",
        }
        
        updated, invoice_data, errors = update_third_invoice_service(id=invoice.id, data=data)
        
        self.assertTrue(updated)
        self.assertEqual(invoice_data['invoice_number'], "INV-001")
        self.assertEqual(invoice_data['status'], "sent")

    def test_update_third_invoice_service_deactivate_invoice(self):
        invoice = ThirdInvoiceFactory(is_active=True)
        
        data = {"is_active": False}
        
        updated, invoice_data, errors = update_third_invoice_service(id=invoice.id, data=data)
        
        self.assertTrue(updated)
        self.assertFalse(invoice_data['is_active'])