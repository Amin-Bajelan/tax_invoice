# src/apps/second_invoice/tests/test_selectors.py

from django.test import TestCase
from uuid import uuid4

from src.apps.second_invoice.selector.get_second_invoice import (
    get_second_invoice_by_id,
    get_list_second_invoice_by_user_id
)
from src.utils.fakers import (
    SecondInvoiceFactory,
    CompanyFactory,
    BuyerFactory,
    UserFactory
)


class TestSecondInvoiceSelectors(TestCase):

    def test_get_second_invoice_by_id_success(self):
        invoice = SecondInvoiceFactory()
        self.assertEqual(get_second_invoice_by_id(second_invoice_id=invoice.id).id, invoice.id)

    def test_get_second_invoice_by_id_with_string_uuid(self):
        invoice = SecondInvoiceFactory()
        self.assertEqual(get_second_invoice_by_id(second_invoice_id=str(invoice.id)).id, invoice.id)

    def test_get_second_invoice_by_id_not_found(self):
        self.assertIsNone(get_second_invoice_by_id(second_invoice_id=uuid4()))

    def test_get_second_invoice_by_id_inactive(self):
        invoice = SecondInvoiceFactory(is_active=False)
        self.assertIsNone(get_second_invoice_by_id(second_invoice_id=invoice.id))

    def test_get_second_invoice_by_id_invalid_uuid(self):
        self.assertIsNone(get_second_invoice_by_id(second_invoice_id="invalid"))

    def test_get_list_second_invoice_by_user_id_success(self):
        user = UserFactory()
        company = CompanyFactory(owner=user)
        buyer = BuyerFactory()
        
        SecondInvoiceFactory(seller=company, buyer=buyer)
        SecondInvoiceFactory(seller=company, buyer=buyer)
        
        result = get_list_second_invoice_by_user_id(user_id=user.id)
        self.assertEqual(len(result), 2)

    def test_get_list_second_invoice_by_user_id_no_invoices(self):
        user = UserFactory()
        result = get_list_second_invoice_by_user_id(user_id=user.id)
        self.assertEqual(result, [])

    def test_get_list_second_invoice_by_user_id_only_active(self):
        user = UserFactory()
        company = CompanyFactory(owner=user)
        buyer = BuyerFactory()
        
        SecondInvoiceFactory(seller=company, buyer=buyer, is_active=True)
        SecondInvoiceFactory(seller=company, buyer=buyer, is_active=False)
        
        result = get_list_second_invoice_by_user_id(user_id=user.id)
        self.assertEqual(len(result), 1)

    def test_get_list_second_invoice_by_user_id_ordered(self):
        user = UserFactory()
        company = CompanyFactory(owner=user)
        buyer = BuyerFactory()
        
        invoice1 = SecondInvoiceFactory(seller=company, buyer=buyer)
        invoice2 = SecondInvoiceFactory(seller=company, buyer=buyer)
        invoice3 = SecondInvoiceFactory(seller=company, buyer=buyer)
        
        result = get_list_second_invoice_by_user_id(user_id=user.id)
        
        self.assertEqual(result[0].id, invoice3.id)
        self.assertEqual(result[1].id, invoice2.id)
        self.assertEqual(result[2].id, invoice1.id)

    def test_get_list_second_invoice_by_user_id_invalid_uuid(self):
        result = get_list_second_invoice_by_user_id(user_id="invalid")
        self.assertEqual(result, [])