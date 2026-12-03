# src/apps/company/tests/test_create_company_service.py

from django.test import TestCase

from src.apps.company.models import Company
from src.apps.company.services.create_company import create_company_service
from src.utils.fakers import UserFactory


class TestCreateCompanyService(TestCase):

    def test_create_company_service_success(self):
        user = UserFactory()
        
        data = {
            "owner": str(user.id),
            "company_name": "Test Company",
            "national_id": "12345678901",
            "economic_code": "123456789012",
            "address": "Test Address",
            "phone": "02112345678",
            "postal_code": "1234567890",
        }
        
        created, company_data, errors = create_company_service(data=data)
        
        self.assertTrue(created)
        self.assertEqual(company_data['company_name'], "Test Company")
        self.assertEqual(errors, {})

    def test_create_company_service_missing_required_fields(self):
        data = {
            "owner": "",
            "company_name": "",
        }
        
        created, company_data, errors = create_company_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('owner', errors['errors'])
        self.assertIn('company_name', errors['errors'])

    def test_create_company_service_invalid_national_id(self):
        user = UserFactory()
        
        data = {
            "owner": str(user.id),
            "company_name": "Test Company",
            "national_id": "1234567890",  # 10 digits
            "address": "Test Address",
        }
        
        created, company_data, errors = create_company_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('national_id', errors['errors'])

    def test_create_company_service_invalid_economic_code(self):
        user = UserFactory()
        
        data = {
            "owner": str(user.id),
            "company_name": "Test Company",
            "economic_code": "12345678901",  # 11 digits
            "address": "Test Address",
        }
        
        created, company_data, errors = create_company_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('economic_code', errors['errors'])

    def test_create_company_service_duplicate_national_id(self):
        user = UserFactory()
        
        Company.objects.create(
            owner=user,
            company_name="Company 1",
            national_id="12345678901",
            economic_code="123456789012",
            address="Address 1",
            phone="02112345678",
            postal_code="1234567890"
        )
        
        data = {
            "owner": str(user.id),
            "company_name": "Company 2",
            "national_id": "12345678901",
            "economic_code": "987654321098",
            "address": "Address 2",
            "phone": "02198765432",
            "postal_code": "0987654321"
        }
        
        created, company_data, errors = create_company_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('national_id', errors['errors'])

    def test_create_company_service_duplicate_economic_code(self):
        user = UserFactory()
        
        Company.objects.create(
            owner=user,
            company_name="Company 1",
            national_id="12345678901",
            economic_code="123456789012",
            address="Address 1",
            phone="02112345678",
            postal_code="1234567890"
        )
        
        data = {
            "owner": str(user.id),
            "company_name": "Company 2",
            "national_id": "98765432109",
            "economic_code": "123456789012",
            "address": "Address 2",
            "phone": "02198765432",
            "postal_code": "0987654321"
        }
        
        created, company_data, errors = create_company_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('economic_code', errors['errors'])