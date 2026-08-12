# src/apps/first_invoice/tests/test_delete_first_invoice.py

from django.test import TestCase
from uuid import uuid4

from src.apps.first_invoice.models import FirstInvoice
from src.apps.first_invoice.selector.delete_first_invoice import delete_first_invoice
from src.utils.fakers import FirstInvoiceFactory


class TestDeleteFirstInvoice(TestCase):

    def test_delete_first_invoice_success(self):
        invoice = FirstInvoiceFactory()
        
        self.assertTrue(delete_first_invoice(first_invoice_id=invoice.id))
        self.assertFalse(FirstInvoice.objects.filter(id=invoice.id).exists())

    def test_delete_first_invoice_with_string_uuid(self):
        invoice = FirstInvoiceFactory()
        
        self.assertTrue(delete_first_invoice(first_invoice_id=str(invoice.id)))
        self.assertFalse(FirstInvoice.objects.filter(id=invoice.id).exists())

    def test_delete_first_invoice_not_found(self):
        self.assertFalse(delete_first_invoice(first_invoice_id=uuid4()))

    def test_delete_first_invoice_invalid_uuid(self):
        self.assertFalse(delete_first_invoice(first_invoice_id="invalid"))

    def test_delete_first_invoice_already_deleted(self):
        invoice = FirstInvoiceFactory()
        invoice.delete()
        
        self.assertFalse(delete_first_invoice(first_invoice_id=invoice.id))