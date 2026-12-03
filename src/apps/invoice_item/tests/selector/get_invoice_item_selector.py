# src/apps/invoice_item/tests/test_get_selectors.py

from django.test import TestCase
from uuid import uuid4

from src.apps.invoice_item.selector.get_invoice_item import (
    get_invoice_item_by_id,
    get_list_invoice_items_by_user_id
)
from src.utils.fakers import (
    InvoiceItemFactory,
    FirstInvoiceFactory,
    SecondInvoiceFactory,
    CompanyFactory,
    BuyerFactory,
    UserFactory
)


class TestGetInvoiceItemSelectors(TestCase):

    def test_get_invoice_item_by_id_success(self):
        item = InvoiceItemFactory()
        result = get_invoice_item_by_id(invoice_item_id=item.id)
        
        self.assertEqual(result.id, item.id)
        self.assertEqual(result.description, item.description)

    def test_get_invoice_item_by_id_with_string_uuid(self):
        item = InvoiceItemFactory()
        result = get_invoice_item_by_id(invoice_item_id=str(item.id))
        
        self.assertEqual(result.id, item.id)

    def test_get_invoice_item_by_id_not_found(self):
        self.assertIsNone(get_invoice_item_by_id(invoice_item_id=uuid4()))

    def test_get_invoice_item_by_id_invalid_uuid(self):
        self.assertIsNone(get_invoice_item_by_id(invoice_item_id="invalid"))

    def test_get_list_invoice_items_by_user_id_success(self):
        user = UserFactory()
        company = CompanyFactory(owner=user)
        buyer = BuyerFactory()
        
        first_invoice = FirstInvoiceFactory(seller=company, buyer=buyer)
        second_invoice = SecondInvoiceFactory(seller=company, buyer=buyer)
        
        InvoiceItemFactory(first_invoice=first_invoice)
        InvoiceItemFactory(first_invoice=first_invoice)
        InvoiceItemFactory(second_invoice=second_invoice)
        
        result = get_list_invoice_items_by_user_id(user_id=user.id)
        self.assertEqual(len(result), 3)

    def test_get_list_invoice_items_by_user_id_with_string_uuid(self):
        user = UserFactory()
        company = CompanyFactory(owner=user)
        buyer = BuyerFactory()
        
        first_invoice = FirstInvoiceFactory(seller=company, buyer=buyer)
        InvoiceItemFactory(first_invoice=first_invoice)
        InvoiceItemFactory(first_invoice=first_invoice)
        
        result = get_list_invoice_items_by_user_id(user_id=str(user.id))
        self.assertEqual(len(result), 2)

    def test_get_list_invoice_items_by_user_id_no_items(self):
        user = UserFactory()
        result = get_list_invoice_items_by_user_id(user_id=user.id)
        
        self.assertEqual(result, [])

    def test_get_list_invoice_items_by_user_id_other_user(self):
        user1 = UserFactory()
        user2 = UserFactory()
        
        company1 = CompanyFactory(owner=user1)
        company2 = CompanyFactory(owner=user2)
        buyer = BuyerFactory()
        
        first_invoice1 = FirstInvoiceFactory(seller=company1, buyer=buyer)
        first_invoice2 = FirstInvoiceFactory(seller=company2, buyer=buyer)
        
        InvoiceItemFactory(first_invoice=first_invoice1)
        InvoiceItemFactory(first_invoice=first_invoice1)
        InvoiceItemFactory(first_invoice=first_invoice2)
        
        result = get_list_invoice_items_by_user_id(user_id=user1.id)
        
        self.assertEqual(len(result), 2)
        for item in result:
            self.assertEqual(item.first_invoice.seller.owner_id, user1.id)

    def test_get_list_invoice_items_by_user_id_ordered(self):
        user = UserFactory()
        company = CompanyFactory(owner=user)
        buyer = BuyerFactory()
        
        first_invoice = FirstInvoiceFactory(seller=company, buyer=buyer)
        
        item1 = InvoiceItemFactory(first_invoice=first_invoice)
        item2 = InvoiceItemFactory(first_invoice=first_invoice)
        item3 = InvoiceItemFactory(first_invoice=first_invoice)
        
        result = get_list_invoice_items_by_user_id(user_id=user.id)
        
        self.assertEqual(result[0].id, item3.id)
        self.assertEqual(result[1].id, item2.id)
        self.assertEqual(result[2].id, item1.id)

    def test_get_list_invoice_items_by_user_id_invalid_uuid(self):
        result = get_list_invoice_items_by_user_id(user_id="invalid")
        self.assertEqual(result, [])