# src/apps/company/tests/test_services.py

from django.test import TestCase
from uuid import uuid4

from src.apps.company.services.get_company import (
    get_company_by_id_service,
    get_list_companyby_user_id_service
)
from src.utils.fakers import CompanyFactory, UserFactory


class TestCompanyServices(TestCase):

    def test_get_company_by_id_service_success(self):
        company = CompanyFactory()
        result = get_company_by_id_service(company_id=company.id)
        
        self.assertIsNotNone(result)
        self.assertEqual(result['id'], str(company.id))
        self.assertEqual(result['company_name'], company.company_name)

    def test_get_company_by_id_service_with_string_uuid(self):
        company = CompanyFactory()
        result = get_company_by_id_service(company_id=str(company.id))
        
        self.assertIsNotNone(result)
        self.assertEqual(result['id'], str(company.id))

    def test_get_company_by_id_service_not_found(self):
        self.assertIsNone(get_company_by_id_service(company_id=uuid4()))

    def test_get_company_by_id_service_inactive(self):
        company = CompanyFactory(is_active=False)
        self.assertIsNone(get_company_by_id_service(company_id=company.id))

    def test_get_company_by_id_service_invalid_uuid(self):
        self.assertIsNone(get_company_by_id_service(company_id="invalid"))

    def test_get_list_companyby_user_id_service_success(self):
        user = UserFactory()
        CompanyFactory(owner=user)
        CompanyFactory(owner=user)
        
        result = get_list_companyby_user_id_service(user_id=user.id)
        
        self.assertEqual(len(result), 2)

    def test_get_list_companyby_user_id_service_no_companies(self):
        user = UserFactory()
        self.assertIsNone(get_list_companyby_user_id_service(user_id=user.id))

    def test_get_list_companyby_user_id_service_only_active(self):
        user = UserFactory()
        CompanyFactory(owner=user, is_active=True)
        CompanyFactory(owner=user, is_active=False)
        
        result = get_list_companyby_user_id_service(user_id=user.id)
        self.assertEqual(len(result), 1)

    def test_get_list_companyby_user_id_service_invalid_uuid(self):
        self.assertIsNone(get_list_companyby_user_id_service(user_id="invalid"))