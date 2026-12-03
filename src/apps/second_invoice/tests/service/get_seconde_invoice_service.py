from django.test import TestCase
from uuid import uuid4

from src.apps.second_invoice.services.get_second_invoice_service import (
    get_second_invoice_by_id_service,
    get_list_second_invoice_by_user_id_service
)
from src.utils.fakers import (
    SecondInvoiceFactory,
    CompanyFactory,
    BuyerFactory,
    UserFactory
)


class TestSecondInvoiceServices(TestCase):

    def test_get_second_invoice_by_id_service_success(self):
        invoice = SecondInvoiceFactory()
        result = get_second_invoice_by_id_service(second_invoice_id=invoice.id)
        
        self.assertIsNotNone(result)
        self.assertEqual(result['id'], str(invoice.id))
        self.assertEqual(result['invoice_number'], invoice.invoice_number)

    def test_get_second_invoice_by_id_service_not_found(self):
        self.assertIsNone(get_second_invoice_by_id_service(second_invoice_id=uuid4()))

    def test_get_second_invoice_by_id_service_inactive(self):
        invoice = SecondInvoiceFactory(is_active=False)
        self.assertIsNone(get_second_invoice_by_id_service(second_invoice_id=invoice.id))

    def test_get_second_invoice_by_id_service_invalid_uuid(self):
        with self.assertRaises(Exception):
            get_second_invoice_by_id_service(second_invoice_id="invalid")

    def test_get_list_second_invoice_by_user_id_service_success(self):
        user = UserFactory()
        company = CompanyFactory(owner=user)
        buyer = BuyerFactory()
        
        SecondInvoiceFactory(seller=company, buyer=buyer)
        SecondInvoiceFactory(seller=company, buyer=buyer)
        
        result = get_list_second_invoice_by_user_id_service(user_id=user.id)
        self.assertEqual(len(result), 2)

    def test_get_list_second_invoice_by_user_id_service_no_invoices(self):
        user = UserFactory()
        self.assertIsNone(get_list_second_invoice_by_user_id_service(user_id=user.id))

    def test_get_list_second_invoice_by_user_id_service_only_active(self):
        user = UserFactory()
        company = CompanyFactory(owner=user)
        buyer = BuyerFactory()
        
        SecondInvoiceFactory(seller=company, buyer=buyer, is_active=True)
        SecondInvoiceFactory(seller=company, buyer=buyer, is_active=False)
        
        result = get_list_second_invoice_by_user_id_service(user_id=user.id)
        self.assertEqual(len(result), 1)

    def test_get_list_second_invoice_by_user_id_service_invalid_uuid(self):
        with self.assertRaises(Exception):
            get_list_second_invoice_by_user_id_service(user_id="invalid")