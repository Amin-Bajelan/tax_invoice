# src/apps/third_invoice/tests/test_services.py

from django.test import TestCase
from uuid import uuid4

from src.apps.third_invoice.services.get_third_invoice_service import (
    get_third_invoice_by_id_service,
    get_list_third_invoice_by_user_id_service
)
from src.utils.fakers import (
    ThirdInvoiceFactory,
    CompanyFactory,
    UserFactory
)


class TestThirdInvoiceServices(TestCase):

    def test_get_third_invoice_by_id_service_success(self):
        invoice = ThirdInvoiceFactory()
        result = get_third_invoice_by_id_service(third_invoice_id=invoice.id)
        
        self.assertIsNotNone(result)
        self.assertEqual(result['id'], str(invoice.id))
        self.assertEqual(result['invoice_number'], invoice.invoice_number)

    def test_get_third_invoice_by_id_service_with_string_uuid(self):
        invoice = ThirdInvoiceFactory()
        result = get_third_invoice_by_id_service(third_invoice_id=str(invoice.id))
        
        self.assertIsNotNone(result)
        self.assertEqual(result['id'], str(invoice.id))

    def test_get_third_invoice_by_id_service_not_found(self):
        self.assertIsNone(get_third_invoice_by_id_service(third_invoice_id=uuid4()))

    def test_get_third_invoice_by_id_service_inactive(self):
        invoice = ThirdInvoiceFactory(is_active=False)
        self.assertIsNone(get_third_invoice_by_id_service(third_invoice_id=invoice.id))

    def test_get_third_invoice_by_id_service_invalid_uuid(self):
        self.assertIsNone(get_third_invoice_by_id_service(third_invoice_id="invalid"))

    def test_get_list_third_invoice_by_user_id_service_success(self):
        user = UserFactory()
        company = CompanyFactory(owner=user)
        
        ThirdInvoiceFactory(seller=company)
        ThirdInvoiceFactory(seller=company)
        
        result = get_list_third_invoice_by_user_id_service(user_id=user.id)
        self.assertEqual(len(result), 2)

    def test_get_list_third_invoice_by_user_id_service_no_invoices(self):
        user = UserFactory()
        self.assertIsNone(get_list_third_invoice_by_user_id_service(user_id=user.id))

    def test_get_list_third_invoice_by_user_id_service_only_active(self):
        user = UserFactory()
        company = CompanyFactory(owner=user)
        
        ThirdInvoiceFactory(seller=company, is_active=True)
        ThirdInvoiceFactory(seller=company, is_active=False)
        
        result = get_list_third_invoice_by_user_id_service(user_id=user.id)
        self.assertEqual(len(result), 1)

    def test_get_list_third_invoice_by_user_id_service_invalid_uuid(self):
        self.assertIsNone(get_list_third_invoice_by_user_id_service(user_id="invalid"))