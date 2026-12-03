# src/apps/invoice_item/tests/test_delete_services.py

from django.test import TestCase
from uuid import uuid4

from src.apps.invoice_item.models import InvoiceItem
from src.apps.invoice_item.services.delete_invoice_item_service import delete_invoice_item_service
from src.utils.fakers import InvoiceItemFactory


class TestDeleteInvoiceItemServices(TestCase):

    def test_delete_invoice_item_service_success(self):
        item = InvoiceItemFactory()
        
        result = delete_invoice_item_service(item_id=item.id)
        
        self.assertTrue(result)
        self.assertFalse(InvoiceItem.objects.filter(id=item.id).exists())

    def test_delete_invoice_item_service_not_found(self):
        self.assertFalse(delete_invoice_item_service(item_id=uuid4()))

    def test_delete_invoice_item_service_invalid_uuid(self):
        with self.assertRaises(Exception):
            delete_invoice_item_service(item_id="invalid")

    def test_delete_invoice_item_service_already_deleted(self):
        item = InvoiceItemFactory()
        item.delete()
        
        self.assertFalse(delete_invoice_item_service(item_id=item.id))