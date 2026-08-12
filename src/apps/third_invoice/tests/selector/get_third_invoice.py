# src/apps/third_invoice/tests/test_selectors.py

from django.test import TestCase
from uuid import uuid4

from src.apps.third_invoice.selector.get_third_invoice import (
    get_third_invoice_by_id,
    get_list_third_invoice_by_user_id
)
from src.utils.fakers import (
    ThirdInvoiceFactory,
    CompanyFactory,
    UserFactory
)


class TestThirdInvoiceSelectors(TestCase):

    def test_get_third_invoice_by_id_success(self):
        invoice = ThirdInvoiceFactory()
        self.assertEqual(get_third_invoice_by_id(third_invoice_id=invoice.id).id, invoice.id)

    def test_get_third_invoice_by_id_with_string_uuid(self):
        invoice = ThirdInvoiceFactory()
        self.assertEqual(get_third_invoice_by_id(third_invoice_id=str(invoice.id)).id, invoice.id)

    def test_get_third_invoice_by_id_not_found(self):
        self.assertIsNone(get_third_invoice_by_id(third_invoice_id=uuid4()))

    def test_get_third_invoice_by_id_inactive(self):
        invoice = ThirdInvoiceFactory(is_active=False)
        self.assertIsNone(get_third_invoice_by_id(third_invoice_id=invoice.id))

    def test_get_third_invoice_by_id_invalid_uuid(self):
        self.assertIsNone(get_third_invoice_by_id(third_invoice_id="invalid"))

    def test_get_list_third_invoice_by_user_id_success(self):
        user = UserFactory()
        company = CompanyFactory(owner=user)
        
        ThirdInvoiceFactory(seller=company)
        ThirdInvoiceFactory(seller=company)
        
        result = get_list_third_invoice_by_user_id(user_id=user.id)
        self.assertEqual(len(result), 2)

    def test_get_list_third_invoice_by_user_id_no_invoices(self):
        user = UserFactory()
        result = get_list_third_invoice_by_user_id(user_id=user.id)
        self.assertEqual(result, [])

    def test_get_list_third_invoice_by_user_id_only_active(self):
        user = UserFactory()
        company = CompanyFactory(owner=user)
        
        ThirdInvoiceFactory(seller=company, is_active=True)
        ThirdInvoiceFactory(seller=company, is_active=False)
        
        result = get_list_third_invoice_by_user_id(user_id=user.id)
        self.assertEqual(len(result), 1)

    def test_get_list_third_invoice_by_user_id_ordered(self):
        user = UserFactory()
        company = CompanyFactory(owner=user)
        
        invoice1 = ThirdInvoiceFactory(seller=company)
        invoice2 = ThirdInvoiceFactory(seller=company)
        invoice3 = ThirdInvoiceFactory(seller=company)
        
        result = get_list_third_invoice_by_user_id(user_id=user.id)
        
        self.assertEqual(result[0].id, invoice3.id)
        self.assertEqual(result[1].id, invoice2.id)
        self.assertEqual(result[2].id, invoice1.id)

    def test_get_list_third_invoice_by_user_id_invalid_uuid(self):
        result = get_list_third_invoice_by_user_id(user_id="invalid")
        self.assertEqual(result, [])