# src/apps/first_invoice/tests/test_delete_first_invoice_service.py

from django.test import TestCase
from uuid import uuid4

from src.apps.first_invoice.models import FirstInvoice
from src.apps.first_invoice.services.delete_first_invoice import delete_first_invoice_service
from src.utils.fakers import FirstInvoiceFactory


class TestDeleteFirstInvoiceService(TestCase):

    def test_delete_first_invoice_service_success(self):
        invoice = FirstInvoiceFactory()
        
        result = delete_first_invoice_service(first_invoice_id=invoice.id)
        
        self.assertTrue(result)
        self.assertFalse(FirstInvoice.objects.filter(id=invoice.id).exists())

    def test_delete_first_invoice_service_with_string_uuid(self):
        invoice = FirstInvoiceFactory()
        
        result = delete_first_invoice_service(first_invoice_id=str(invoice.id))
        
        self.assertTrue(result)
        self.assertFalse(FirstInvoice.objects.filter(id=invoice.id).exists())

    def test_delete_first_invoice_service_not_found(self):
        self.assertFalse(delete_first_invoice_service(first_invoice_id=uuid4()))

    def test_delete_first_invoice_service_invalid_uuid(self):
        self.assertFalse(delete_first_invoice_service(first_invoice_id="invalid"))

    def test_delete_first_invoice_service_already_deleted(self):
        invoice = FirstInvoiceFactory()
        invoice.delete()
        
        self.assertFalse(delete_first_invoice_service(first_invoice_id=invoice.id))