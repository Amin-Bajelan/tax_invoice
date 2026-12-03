# src/apps/company/tests/test_update_company_service.py

from django.test import TestCase
from django.contrib.auth import get_user_model
from uuid import uuid4

from src.apps.company.models import Company
from src.apps.company.services.update_company import update_company_service
from src.utils.fakers import CompanyFactory, UserFactory

User = get_user_model()


class TestUpdateCompanyService(TestCase):

    def test_update_company_service_success(self):
        company = CompanyFactory()
        new_user = UserFactory()
        
        data = {
            "company_name": "Updated Company",
            "national_id": "98765432109",
            "economic_code": "987654321098",
            "address": "Updated Address",
            "phone": "02198765432",
            "postal_code": "0987654321",
            "owner": str(new_user.id),
        }
        
        updated, company_data, errors = update_company_service(id=company.id, data=data)
        
        self.assertTrue(updated)
        self.assertEqual(company_data['company_name'], "Updated Company")
        self.assertEqual(company_data['national_id'], "98765432109")
        self.assertEqual(company_data['address'], "Updated Address")
        self.assertEqual(errors, {})
        
        # Check database
        updated_company = Company.objects.get(id=company.id)
        self.assertEqual(updated_company.company_name, "Updated Company")

    def test_update_company_service_partial_update(self):
        company = CompanyFactory(company_name="Original Name")
        
        data = {"company_name": "Updated Name Only"}
        
        updated, company_data, errors = update_company_service(id=company.id, data=data)
        
        self.assertTrue(updated)
        self.assertEqual(company_data['company_name'], "Updated Name Only")

    def test_update_company_service_with_string_uuid(self):
        company = CompanyFactory()
        
        data = {"company_name": "Updated Company"}
        
        updated, company_data, errors = update_company_service(id=str(company.id), data=data)
        
        self.assertTrue(updated)
        self.assertEqual(company_data['company_name'], "Updated Company")

    def test_update_company_service_not_found(self):
        data = {"company_name": "Updated Company"}
        
        with self.assertRaises(Exception):
            update_company_service(id=uuid4(), data=data)

    def test_update_company_service_invalid_uuid(self):
        data = {"company_name": "Updated Company"}
        
        with self.assertRaises(Exception):
            update_company_service(id="invalid-uuid", data=data)

    def test_update_company_service_invalid_national_id(self):
        company = CompanyFactory()
        
        data = {"national_id": "1234567890"}  # 10 digits instead of 11
        
        updated, company_data, errors = update_company_service(id=company.id, data=data)
        
        self.assertFalse(updated)
        self.assertIsNone(company_data)
        self.assertIn('national_id', errors['errors'])

    def test_update_company_service_invalid_economic_code(self):
        company = CompanyFactory()
        
        data = {"economic_code": "12345678901"}  # 11 digits instead of 12
        
        updated, company_data, errors = update_company_service(id=company.id, data=data)
        
        self.assertFalse(updated)
        self.assertIsNone(company_data)
        self.assertIn('economic_code', errors['errors'])

    def test_update_company_service_duplicate_national_id(self):
        company1 = CompanyFactory(national_id="12345678901")
        company2 = CompanyFactory(national_id="98765432109")
        
        data = {"national_id": "12345678901"}
        
        updated, company_data, errors = update_company_service(id=company2.id, data=data)
        
        self.assertFalse(updated)
        self.assertIsNone(company_data)
        self.assertIn('national_id', errors['errors'])

    def test_update_company_service_duplicate_economic_code(self):
        company1 = CompanyFactory(economic_code="123456789012")
        company2 = CompanyFactory(economic_code="987654321098")
        
        data = {"economic_code": "123456789012"}
        
        updated, company_data, errors = update_company_service(id=company2.id, data=data)
        
        self.assertFalse(updated)
        self.assertIsNone(company_data)
        self.assertIn('economic_code', errors['errors'])

    def test_update_company_service_same_national_id_no_error(self):
        company = CompanyFactory(national_id="12345678901")
        
        data = {
            "national_id": "12345678901",
            "company_name": "Updated Name",
        }
        
        updated, company_data, errors = update_company_service(id=company.id, data=data)
        
        self.assertTrue(updated)
        self.assertEqual(company_data['company_name'], "Updated Name")
        self.assertEqual(company_data['national_id'], "12345678901")

    def test_update_company_service_deactivate_company(self):
        company = CompanyFactory(is_active=True)
        
        data = {"is_active": False}
        
        updated, company_data, errors = update_company_service(id=company.id, data=data)
        
        self.assertTrue(updated)
        self.assertFalse(company_data['is_active'])
        
        # Check database
        updated_company = Company.objects.get(id=company.id)
        self.assertFalse(updated_company.is_active)