
from django.test import TestCase
from uuid import uuid4
from src.apps.company.models.models import Company
from src.apps.company.selector.delete_company import delete_company
from src.utils.fakers import CompanyFactory


class TestDeleteCompany(TestCase):

    def test_delete_company_success(self):
        company = CompanyFactory()
        
        self.assertTrue(delete_company(company_id=company.id))
        self.assertFalse(Company.objects.filter(id=company.id).exists())

    def test_delete_company_with_string_uuid(self):
        company = CompanyFactory()
        
        self.assertTrue(delete_company(company_id=str(company.id)))
        self.assertFalse(Company.objects.filter(id=company.id).exists())

    def test_delete_company_not_found(self):
        self.assertFalse(delete_company(company_id=uuid4()))

    def test_delete_company_invalid_uuid(self):
        self.assertFalse(delete_company(company_id="invalid"))

    def test_delete_company_already_deleted(self):
        company = CompanyFactory()
        company.delete()
        
        self.assertFalse(delete_company(company_id=company.id))