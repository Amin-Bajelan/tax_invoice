# src/apps/invoice_item/tests/test_delete_selectors.py

from django.test import TestCase
from uuid import uuid4

from src.apps.invoice_item.models import InvoiceItem
from src.apps.invoice_item.selector.delete_invoice_item import delete_invoice_item
from src.utils.fakers import InvoiceItemFactory


class TestDeleteInvoiceItemSelectors(TestCase):

    def test_delete_invoice_item_success(self):
        item = InvoiceItemFactory()
        
        result = delete_invoice_item(invoice_item_id=item.id)
        
        self.assertTrue(result)
        self.assertFalse(InvoiceItem.objects.filter(id=item.id).exists())

    def test_delete_invoice_item_with_string_uuid(self):
        item = InvoiceItemFactory()
        
        result = delete_invoice_item(invoice_item_id=str(item.id))
        
        self.assertTrue(result)
        self.assertFalse(InvoiceItem.objects.filter(id=item.id).exists())

    def test_delete_invoice_item_not_found(self):
        result = delete_invoice_item(invoice_item_id=uuid4())
        
        self.assertFalse(result)

    def test_delete_invoice_item_invalid_uuid(self):
        result = delete_invoice_item(invoice_item_id="invalid-uuid")
        
        self.assertFalse(result)

    def test_delete_invoice_item_already_deleted(self):
        item = InvoiceItemFactory()
        item.delete()
        
        result = delete_invoice_item(invoice_item_id=item.id)
        
        self.assertFalse(result)