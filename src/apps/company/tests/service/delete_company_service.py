# src/apps/company/tests/test_delete_company_service.py

from django.test import TestCase
from uuid import uuid4

from src.apps.company.models import Company
from src.apps.company.services.delete_company import delete_comany_service
from src.utils.fakers import CompanyFactory


class TestDeleteCompanyService(TestCase):

    def test_delete_company_service_success(self):
        company = CompanyFactory()
        
        result = delete_comany_service(company_id=company.id)
        
        self.assertTrue(result)
        self.assertFalse(Company.objects.filter(id=company.id).exists())

    def test_delete_company_service_with_string_uuid(self):
        company = CompanyFactory()
        
        result = delete_comany_service(company_id=str(company.id))
        
        self.assertTrue(result)
        self.assertFalse(Company.objects.filter(id=company.id).exists())

    def test_delete_company_service_not_found(self):
        self.assertFalse(delete_comany_service(company_id=uuid4()))

    def test_delete_company_service_invalid_uuid(self):
        self.assertFalse(delete_comany_service(company_id="invalid"))

    def test_delete_company_service_already_deleted(self):
        company = CompanyFactory()
        company.delete()
        
        self.assertFalse(delete_comany_service(company_id=company.id))