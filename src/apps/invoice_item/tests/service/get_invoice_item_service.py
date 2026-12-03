# src/apps/invoice_item/tests/test_get_services.py

from django.test import TestCase
from uuid import uuid4

from src.apps.invoice_item.services import (
    get_invoice_item_by_id_service,
    get_list_invoice_items_by_user_id_service
)
from src.utils.fakers import (
    InvoiceItemFactory,
    FirstInvoiceFactory,
    SecondInvoiceFactory,
    CompanyFactory,
    BuyerFactory,
    UserFactory
)


class TestGetInvoiceItemServices(TestCase):

    def test_get_invoice_item_by_id_service_success(self):
        item = InvoiceItemFactory()
        result = get_invoice_item_by_id_service(item_id=item.id)
        
        self.assertIsNotNone(result)
        self.assertEqual(result['id'], str(item.id))
        self.assertEqual(result['description'], item.description)

    def test_get_invoice_item_by_id_service_not_found(self):
        self.assertIsNone(get_invoice_item_by_id_service(item_id=uuid4()))

    def test_get_invoice_item_by_id_service_invalid_uuid(self):
        with self.assertRaises(Exception):
            get_invoice_item_by_id_service(item_id="invalid")

    def test_get_list_invoice_items_by_user_id_service_success(self):
        user = UserFactory()
        company = CompanyFactory(owner=user)
        buyer = BuyerFactory()
        
        first_invoice = FirstInvoiceFactory(seller=company, buyer=buyer)
        second_invoice = SecondInvoiceFactory(seller=company, buyer=buyer)
        
        InvoiceItemFactory(first_invoice=first_invoice)
        InvoiceItemFactory(first_invoice=first_invoice)
        InvoiceItemFactory(second_invoice=second_invoice)
        
        result = get_list_invoice_items_by_user_id_service(user_id=user.id)
        self.assertEqual(len(result), 3)

    def test_get_list_invoice_items_by_user_id_service_no_items(self):
        user = UserFactory()
        self.assertIsNone(get_list_invoice_items_by_user_id_service(user_id=user.id))

    def test_get_list_invoice_items_by_user_id_service_invalid_uuid(self):
        with self.assertRaises(Exception):
            get_list_invoice_items_by_user_id_service(user_id="invalid")