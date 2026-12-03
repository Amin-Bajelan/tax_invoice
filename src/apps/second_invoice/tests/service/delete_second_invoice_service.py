# src/apps/second_invoice/tests/test_delete_second_invoice_service.py

from django.test import TestCase
from uuid import uuid4

from src.apps.second_invoice.models import SecondInvoice
from src.apps.second_invoice.services.delete_second_invoice_service import delete_second_invoice_service
from src.utils.fakers import SecondInvoiceFactory


class TestDeleteSecondInvoiceService(TestCase):

    def test_delete_second_invoice_service_success(self):
        invoice = SecondInvoiceFactory()
        
        result = delete_second_invoice_service(second_invoice_id=invoice.id)
        
        self.assertTrue(result)
        self.assertFalse(SecondInvoice.objects.filter(id=invoice.id).exists())

    def test_delete_second_invoice_service_not_found(self):
        self.assertFalse(delete_second_invoice_service(second_invoice_id=uuid4()))

    def test_delete_second_invoice_service_invalid_uuid(self):
        with self.assertRaises(Exception):
            delete_second_invoice_service(second_invoice_id="invalid")

    def test_delete_second_invoice_service_already_deleted(self):
        invoice = SecondInvoiceFactory()
        invoice.delete()
        
        self.assertFalse(delete_second_invoice_service(second_invoice_id=invoice.id))