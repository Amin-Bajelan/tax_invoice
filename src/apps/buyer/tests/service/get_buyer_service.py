# src/apps/buyer/tests/test_services.py

from django.test import TestCase
from uuid import uuid4

from src.apps.buyer.services.get_buyer import (
    get_buyer_by_id_service,
    get_list_buyers_by_company_id_service
)
from src.utils.fakers import BuyerFactory, CompanyFactory


class TestBuyerServices(TestCase):

    def test_get_buyer_by_id_service_success(self):
        buyer = BuyerFactory()
        result = get_buyer_by_id_service(buyer_id=buyer.id)
        
        self.assertIsNotNone(result)
        self.assertEqual(result['id'], str(buyer.id))
        self.assertEqual(result['name'], buyer.name)

    def test_get_buyer_by_id_service_with_string_uuid(self):
        buyer = BuyerFactory()
        result = get_buyer_by_id_service(buyer_id=str(buyer.id))
        
        self.assertIsNotNone(result)
        self.assertEqual(result['id'], str(buyer.id))

    def test_get_buyer_by_id_service_not_found(self):
        self.assertIsNone(get_buyer_by_id_service(buyer_id=uuid4()))

    def test_get_buyer_by_id_service_inactive(self):
        buyer = BuyerFactory(is_active=False)
        self.assertIsNone(get_buyer_by_id_service(buyer_id=buyer.id))

    def test_get_buyer_by_id_service_invalid_uuid(self):
        self.assertIsNone(get_buyer_by_id_service(buyer_id="invalid"))

    def test_get_list_buyers_by_company_id_service_success(self):
        company = CompanyFactory()
        BuyerFactory(company=company)
        BuyerFactory(company=company)
        
        result = get_list_buyers_by_company_id_service(company_id=company.id)
        
        self.assertEqual(len(result), 2)

    def test_get_list_buyers_by_company_id_service_no_buyers(self):
        company = CompanyFactory()
        self.assertIsNone(get_list_buyers_by_company_id_service(company_id=company.id))

    def test_get_list_buyers_by_company_id_service_only_active(self):
        company = CompanyFactory()
        BuyerFactory(company=company, is_active=True)
        BuyerFactory(company=company, is_active=False)
        
        result = get_list_buyers_by_company_id_service(company_id=company.id)
        self.assertEqual(len(result), 1)

    def test_get_list_buyers_by_company_id_service_invalid_uuid(self):
        self.assertIsNone(get_list_buyers_by_company_id_service(company_id="invalid"))