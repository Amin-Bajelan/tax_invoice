from django.test import TestCase
from src.apps.company.models.models import Company
from src.utils.fakers.user import UserFactory
from uuid import uuid4
from faker import Faker
import random
import string


class TestCompanyModel(TestCase):
    
    def setUp(self):
        self.user = UserFactory()
        self.f = Faker()
    
    def test_create_company(self):
        """Test creating a company"""
        company = Company.objects.create(
            id=uuid4(),
            owner=self.user,
            company_name=self.f.company(),
            national_id=''.join(random.choices(string.digits, k=11)),
            economic_code=''.join(random.choices(string.digits, k=12)),
            address=self.f.address(),
            phone='091' + ''.join(random.choices(string.digits, k=8)),
            postal_code=''.join(random.choices(string.digits, k=10)),
            is_active=True,
        )

        self.assertIsNotNone(company.id)
        self.assertEqual(company.owner, self.user)
        self.assertEqual(len(company.national_id), 11)
        self.assertEqual(len(company.economic_code), 12)
