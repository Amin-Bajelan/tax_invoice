from django.test import TestCase
from src.utils.fakers.company import CompanyFactory
from src.apps.buyer.models.models import Buyer
from uuid import uuid4
from faker import Faker
import random
import string


class TestBuyer(TestCase):
    def setUp(self):
        self.our_company = CompanyFactory()
        self.f = Faker()
        
    def test_model_buyer(self):
        self.our_buyer = Buyer.objects.create(
            id=uuid4(),
            company=self.our_company,
            name=self.f.name(), 
            national_id=''.join(random.choices(string.digits, k=11)), 
            economic_code=''.join(random.choices(string.digits, k=12)),
            address=self.f.address(),
            phone='09' + ''.join(random.choices(string.digits, k=9)),
            postal_code=''.join(random.choices(string.digits, k=10)),
        )
        
        self.assertIsNotNone(self.our_buyer.id)
        self.assertEqual(self.our_buyer.company, self.our_company)
        self.assertEqual(len(self.our_buyer.national_id), 11)
        self.assertEqual(len(self.our_buyer.phone), 11)
        
