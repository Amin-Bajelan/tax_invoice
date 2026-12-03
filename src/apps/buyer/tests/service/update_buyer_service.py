# src/apps/buyer/tests/test_update_buyer_service.py

from django.test import TestCase
from uuid import uuid4

from src.apps.buyer.models import Buyer
from src.apps.buyer.services.update_buyer import update_buyer_service
from src.utils.fakers import BuyerFactory, CompanyFactory


class TestUpdateBuyerService(TestCase):

    def test_update_buyer_service_success(self):
        buyer = BuyerFactory()
        new_company = CompanyFactory()
        
        data = {
            "name": "Updated Buyer",
            "national_id": "98765432109",
            "address": "Updated Address",
            "company": str(new_company.id),
        }
        
        updated, buyer_data, errors = update_buyer_service(id=buyer.id, data=data)
        
        self.assertTrue(updated)
        self.assertEqual(buyer_data['name'], "Updated Buyer")
        self.assertEqual(buyer_data['address'], "Updated Address")

    def test_update_buyer_service_partial_update(self):
        buyer = BuyerFactory(name="Original Name")
        
        data = {"name": "Updated Name"}
        
        updated, buyer_data, errors = update_buyer_service(id=buyer.id, data=data)
        
        self.assertTrue(updated)
        self.assertEqual(buyer_data['name'], "Updated Name")

    def test_update_buyer_service_invalid_company(self):
        buyer = BuyerFactory()
        
        data = {"company": "invalid-uuid"}
        
        updated, buyer_data, errors = update_buyer_service(id=buyer.id, data=data)
        
        self.assertFalse(updated)
        self.assertIn('company', errors['errors'])

    def test_update_buyer_service_invalid_national_id(self):
        buyer = BuyerFactory()
        
        data = {"national_id": "1234567890"}  # 10 digits
        
        updated, buyer_data, errors = update_buyer_service(id=buyer.id, data=data)
        
        self.assertFalse(updated)
        self.assertIn('national_id', errors['errors'])

    def test_update_buyer_service_duplicate_national_id(self):
        company = CompanyFactory()
        buyer1 = BuyerFactory(company=company, national_id="12345678901")
        buyer2 = BuyerFactory(company=company, national_id="98765432109")
        
        data = {"national_id": "12345678901"}
        
        updated, buyer_data, errors = update_buyer_service(id=buyer2.id, data=data)
        
        self.assertFalse(updated)
        self.assertIn('national_id', errors['errors'])

    def test_update_buyer_service_duplicate_national_id_different_company(self):
        company1 = CompanyFactory()
        company2 = CompanyFactory()
        
        buyer1 = BuyerFactory(company=company1, national_id="12345678901")
        buyer2 = BuyerFactory(company=company2, national_id="98765432109")
        
        data = {"national_id": "12345678901"}
        
        updated, buyer_data, errors = update_buyer_service(id=buyer2.id, data=data)
        
        self.assertTrue(updated)
        self.assertEqual(buyer_data['national_id'], "12345678901")

    def test_update_buyer_service_deactivate_buyer(self):
        buyer = BuyerFactory(is_active=True)
        
        data = {"is_active": False}
        
        updated, buyer_data, errors = update_buyer_service(id=buyer.id, data=data)
        
        self.assertTrue(updated)
        self.assertFalse(buyer_data['is_active'])