# src/apps/third_invoice/tests/test_delete_third_invoice.py

from django.test import TestCase
from uuid import uuid4

from src.apps.third_invoice.models import ThirdInvoice
from src.apps.third_invoice.selector.delete_third_invoice import delete_third_invoice_by_id
from src.utils.fakers import ThirdInvoiceFactory


class TestDeleteThirdInvoice(TestCase):

    def test_delete_third_invoice_success(self):
        invoice = ThirdInvoiceFactory()
        
        self.assertTrue(delete_third_invoice_by_id(third_invoice_id=invoice.id))
        self.assertFalse(ThirdInvoice.objects.filter(id=invoice.id).exists())

    def test_delete_third_invoice_with_string_uuid(self):
        invoice = ThirdInvoiceFactory()
        
        self.assertTrue(delete_third_invoice_by_id(third_invoice_id=str(invoice.id)))
        self.assertFalse(ThirdInvoice.objects.filter(id=invoice.id).exists())

    def test_delete_third_invoice_not_found(self):
        self.assertFalse(delete_third_invoice_by_id(third_invoice_id=uuid4()))

    def test_delete_third_invoice_invalid_uuid(self):
        self.assertFalse(delete_third_invoice_by_id(third_invoice_id="invalid"))

    def test_delete_third_invoice_already_deleted(self):
        invoice = ThirdInvoiceFactory()
        invoice.delete()
        
        self.assertFalse(delete_third_invoice_by_id(third_invoice_id=invoice.id))