# src/apps/buyer/tests/test_create_buyer_service.py

from django.test import TestCase

from src.apps.buyer.models import Buyer
from src.apps.buyer.services.create_buyer import create_buyer_service
from src.utils.fakers import CompanyFactory


class TestCreateBuyerService(TestCase):

    def test_create_buyer_service_success(self):
        company = CompanyFactory()
        
        data = {
            "company": str(company.id),
            "name": "Test Buyer",
            "national_id": "12345678901",
            "economic_code": "123456789012",
            "address": "Test Address",
            "phone": "09121234567",
            "postal_code": "1234567890",
        }
        
        created, buyer_data, errors = create_buyer_service(data=data)
        
        self.assertTrue(created)
        self.assertEqual(buyer_data['name'], "Test Buyer")
        self.assertEqual(errors, {})

    def test_create_buyer_service_without_optional_fields(self):
        company = CompanyFactory()
        
        data = {
            "company": str(company.id),
            "name": "Test Buyer",
            "address": "Test Address",
        }
        
        created, buyer_data, errors = create_buyer_service(data=data)
        
        self.assertTrue(created)
        self.assertIsNone(buyer_data['national_id'])
        self.assertIsNone(buyer_data['economic_code'])

    def test_create_buyer_service_invalid_company(self):
        data = {
            "company": "invalid-uuid",
            "name": "Test Buyer",
            "address": "Test Address",
        }
        
        created, buyer_data, errors = create_buyer_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('company', errors['errors'])

    def test_create_buyer_service_missing_required_fields(self):
        data = {
            "company": "",
            "name": "",
        }
        
        created, buyer_data, errors = create_buyer_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('company', errors['errors'])
        self.assertIn('name', errors['errors'])

    def test_create_buyer_service_invalid_national_id(self):
        company = CompanyFactory()
        
        data = {
            "company": str(company.id),
            "name": "Test Buyer",
            "national_id": "1234567890",  # 10 digits instead of 11
            "address": "Test Address",
        }
        
        created, buyer_data, errors = create_buyer_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('national_id', errors['errors'])

    def test_create_buyer_service_duplicate_national_id(self):
        company = CompanyFactory()
        
        Buyer.objects.create(
            company=company,
            name="Buyer 1",
            national_id="12345678901",
            address="Address 1"
        )
        
        data = {
            "company": str(company.id),
            "name": "Buyer 2",
            "national_id": "12345678901",
            "address": "Address 2",
        }
        
        created, buyer_data, errors = create_buyer_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('national_id', errors['errors'])

    def test_create_buyer_service_duplicate_national_id_different_company(self):
        company1 = CompanyFactory()
        company2 = CompanyFactory()
        
        Buyer.objects.create(
            company=company1,
            name="Buyer 1",
            national_id="12345678901",
            address="Address 1"
        )
        
        data = {
            "company": str(company2.id),
            "name": "Buyer 2",
            "national_id": "12345678901",
            "address": "Address 2",
        }
        
        created, buyer_data, errors = create_buyer_service(data=data)
        
        self.assertTrue(created)
        self.assertEqual(buyer_data['national_id'], "12345678901")