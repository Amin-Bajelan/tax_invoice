# src/apps/second_invoice/tests/test_delete_second_invoice.py

from django.test import TestCase
from uuid import uuid4

from src.apps.second_invoice.models import SecondInvoice
from src.apps.second_invoice.selector.delete_second_invoice import delete_second_invoice
from src.utils.fakers import SecondInvoiceFactory


class TestDeleteSecondInvoice(TestCase):

    def test_delete_second_invoice_success(self):
        invoice = SecondInvoiceFactory()
        
        self.assertTrue(delete_second_invoice(second_invoice_id=invoice.id))
        self.assertFalse(SecondInvoice.objects.filter(id=invoice.id).exists())

    def test_delete_second_invoice_with_string_uuid(self):
        invoice = SecondInvoiceFactory()
        
        self.assertTrue(delete_second_invoice(second_invoice_id=str(invoice.id)))
        self.assertFalse(SecondInvoice.objects.filter(id=invoice.id).exists())

    def test_delete_second_invoice_not_found(self):
        self.assertFalse(delete_second_invoice(second_invoice_id=uuid4()))

    def test_delete_second_invoice_invalid_uuid(self):
        self.assertFalse(delete_second_invoice(second_invoice_id="invalid"))

    def test_delete_second_invoice_already_deleted(self):
        invoice = SecondInvoiceFactory()
        invoice.delete()
        
        self.assertFalse(delete_second_invoice(second_invoice_id=invoice.id))