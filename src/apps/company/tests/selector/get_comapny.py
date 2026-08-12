# src/apps/company/tests/test_selectors.py

from django.test import TestCase
from uuid import uuid4

from src.apps.company.selector.get_company import (
    get_company_by_id,
    get_user_companys_by_id
)
from src.utils.fakers import CompanyFactory,UserFactory


class TestCompanySelectors(TestCase):

    def test_get_company_by_id_success(self):
        company = CompanyFactory()
        result = get_company_by_id(company_id=company.id)
        
        self.assertEqual(result.id, company.id)

    def test_get_company_by_id_not_found(self):
        self.assertIsNone(get_company_by_id(company_id=uuid4()))

    def test_get_company_by_id_inactive(self):
        company = CompanyFactory(is_active=False)
        self.assertIsNone(get_company_by_id(company_id=company.id))

    def test_get_company_by_id_invalid_uuid(self):
        self.assertIsNone(get_company_by_id(company_id="invalid"))

    def test_get_user_companys_by_id_success(self):
        user = UserFactory()
        CompanyFactory(owner=user)
        CompanyFactory(owner=user)
        
        result = get_user_companys_by_id(user_id=user.id)
        self.assertEqual(len(result), 2)

    def test_get_user_companys_by_id_no_companies(self):
        user = UserFactory()
        result = get_user_companys_by_id(user_id=user.id)
        self.assertEqual(result, [])

    def test_get_user_companys_by_id_only_active(self):
        user = UserFactory()
        CompanyFactory(owner=user, is_active=True)
        CompanyFactory(owner=user, is_active=False)
        
        result = get_user_companys_by_id(user_id=user.id)
        self.assertEqual(len(result), 1)

    def test_get_user_companys_by_id_invalid_uuid(self):
        self.assertIsNone(get_user_companys_by_id(user_id="invalid"))