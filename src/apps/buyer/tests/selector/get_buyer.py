# src/apps/buyer/tests/test_selectors.py

from django.test import TestCase
from uuid import uuid4

from src.apps.buyer.selector.get_buyer import (
    get_buyer_by_id,
    get_list_buyers_by_company_id
)
from src.utils.fakers import BuyerFactory, CompanyFactory


class TestBuyerSelectors(TestCase):

    def test_get_buyer_by_id_success(self):
        buyer = BuyerFactory()
        self.assertEqual(get_buyer_by_id(buyer_id=buyer.id).id, buyer.id)

    def test_get_buyer_by_id_with_string_uuid(self):
        buyer = BuyerFactory()
        self.assertEqual(get_buyer_by_id(buyer_id=str(buyer.id)).id, buyer.id)

    def test_get_buyer_by_id_not_found(self):
        self.assertIsNone(get_buyer_by_id(buyer_id=uuid4()))

    def test_get_buyer_by_id_inactive(self):
        buyer = BuyerFactory(is_active=False)
        self.assertIsNone(get_buyer_by_id(buyer_id=buyer.id))

    def test_get_buyer_by_id_invalid_uuid(self):
        self.assertIsNone(get_buyer_by_id(buyer_id="invalid"))

    def test_get_list_buyers_by_company_id_success(self):
        company = CompanyFactory()
        BuyerFactory(company=company)
        BuyerFactory(company=company)
        
        result = get_list_buyers_by_company_id(company_id=company.id)
        self.assertEqual(len(result), 2)

    def test_get_list_buyers_by_company_id_no_buyers(self):
        company = CompanyFactory()
        result = get_list_buyers_by_company_id(company_id=company.id)
        self.assertEqual(result, [])

    def test_get_list_buyers_by_company_id_only_active(self):
        company = CompanyFactory()
        BuyerFactory(company=company, is_active=True)
        BuyerFactory(company=company, is_active=False)
        
        result = get_list_buyers_by_company_id(company_id=company.id)
        self.assertEqual(len(result), 1)

    def test_get_list_buyers_by_company_id_invalid_uuid(self):
        self.assertIsNone(get_list_buyers_by_company_id(company_id="invalid"))