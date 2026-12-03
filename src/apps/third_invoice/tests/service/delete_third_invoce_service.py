# src/apps/third_invoice/tests/test_delete_third_invoice_service.py

from django.test import TestCase
from uuid import uuid4

from src.apps.third_invoice.models import ThirdInvoice
from src.apps.third_invoice.services.delete_third_invoice_service import delete_third_invoice_service
from src.utils.fakers import ThirdInvoiceFactory


class TestDeleteThirdInvoiceService(TestCase):

    def test_delete_third_invoice_service_success(self):
        invoice = ThirdInvoiceFactory()
        
        result = delete_third_invoice_service(third_invoice_id=invoice.id)
        
        self.assertTrue(result)
        self.assertFalse(ThirdInvoice.objects.filter(id=invoice.id).exists())

    def test_delete_third_invoice_service_with_string_uuid(self):
        invoice = ThirdInvoiceFactory()
        
        result = delete_third_invoice_service(third_invoice_id=str(invoice.id))
        
        self.assertTrue(result)
        self.assertFalse(ThirdInvoice.objects.filter(id=invoice.id).exists())

    def test_delete_third_invoice_service_not_found(self):
        self.assertFalse(delete_third_invoice_service(third_invoice_id=uuid4()))

    def test_delete_third_invoice_service_invalid_uuid(self):
        self.assertFalse(delete_third_invoice_service(third_invoice_id="invalid"))

    def test_delete_third_invoice_service_already_deleted(self):
        invoice = ThirdInvoiceFactory()
        invoice.delete()
        
        self.assertFalse(delete_third_invoice_service(third_invoice_id=invoice.id))