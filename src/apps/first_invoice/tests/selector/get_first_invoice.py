# src/apps/first_invoice/tests/test_selectors.py

from django.test import TestCase
from uuid import uuid4

from src.apps.first_invoice.selector.get_first_invoice import (
    get_first_invoice_by_id,
    get_list_first_invoice_by_owner_id
)
from src.utils.fakers import (
    FirstInvoiceFactory,
    CompanyFactory,
    BuyerFactory,
    UserFactory
)


class TestFirstInvoiceSelectors(TestCase):

    def test_get_first_invoice_by_id_success(self):
        invoice = FirstInvoiceFactory()
        self.assertEqual(get_first_invoice_by_id(invoice_id=invoice.id).id, invoice.id)

    def test_get_first_invoice_by_id_with_string_uuid(self):
        invoice = FirstInvoiceFactory()
        self.assertEqual(get_first_invoice_by_id(invoice_id=str(invoice.id)).id, invoice.id)

    def test_get_first_invoice_by_id_not_found(self):
        self.assertIsNone(get_first_invoice_by_id(invoice_id=uuid4()))

    def test_get_first_invoice_by_id_inactive(self):
        invoice = FirstInvoiceFactory(is_active=False)
        self.assertIsNone(get_first_invoice_by_id(invoice_id=invoice.id))

    def test_get_first_invoice_by_id_invalid_uuid(self):
        self.assertIsNone(get_first_invoice_by_id(invoice_id="invalid"))

    def test_get_list_first_invoice_by_owner_id_success(self):
        user = UserFactory()
        company = CompanyFactory(owner=user)
        buyer = BuyerFactory()
        
        FirstInvoiceFactory(seller=company, buyer=buyer)
        FirstInvoiceFactory(seller=company, buyer=buyer)
        
        result = get_list_first_invoice_by_owner_id(user_id=user.id)
        self.assertEqual(len(result), 2)

    def test_get_list_first_invoice_by_owner_id_no_invoices(self):
        user = UserFactory()
        self.assertIsNone(get_list_first_invoice_by_owner_id(user_id=user.id))

    def test_get_list_first_invoice_by_owner_id_only_active(self):
        user = UserFactory()
        company = CompanyFactory(owner=user)
        buyer = BuyerFactory()
        
        FirstInvoiceFactory(seller=company, buyer=buyer, is_active=True)
        FirstInvoiceFactory(seller=company, buyer=buyer, is_active=False)
        
        result = get_list_first_invoice_by_owner_id(user_id=user.id)
        self.assertEqual(len(result), 1)

    def test_get_list_first_invoice_by_owner_id_ordered(self):
        user = UserFactory()
        company = CompanyFactory(owner=user)
        buyer = BuyerFactory()
        
        invoice1 = FirstInvoiceFactory(seller=company, buyer=buyer)
        invoice2 = FirstInvoiceFactory(seller=company, buyer=buyer)
        invoice3 = FirstInvoiceFactory(seller=company, buyer=buyer)
        
        result = get_list_first_invoice_by_owner_id(user_id=user.id)
        
        self.assertEqual(result[0].id, invoice3.id)
        self.assertEqual(result[1].id, invoice2.id)
        self.assertEqual(result[2].id, invoice1.id)

    def test_get_list_first_invoice_by_owner_id_invalid_uuid(self):
        self.assertIsNone(get_list_first_invoice_by_owner_id(user_id="invalid"))