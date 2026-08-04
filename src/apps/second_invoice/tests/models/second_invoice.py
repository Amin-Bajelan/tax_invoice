from django.test import TestCase
from src.utils.fakers.company import CompanyFactory
from src.utils.fakers.buyer import BuyerFactory
from decimal import Decimal
from uuid import uuid4
from faker import Faker
from src.apps.second_invoice.models.models import SecondInvoice


class TestSecondInvoice(TestCase):
    
    def setUp(self):
        self.f = Faker()
        self.company = CompanyFactory()
        self.buyer = BuyerFactory()
        
        self.object = SecondInvoice.objects.create(
            id=uuid4(),
            seller=self.company,
            buyer=self.buyer,
            invoice_number=f'SINV-{self.f.random_number(digits=6)}',
            issue_datetime=self.f.date_time_this_year(),
            payment_method='cash',
            tax_rate=Decimal(str(self.f.random_number(digits=2))),
            tax_amount=Decimal(str(self.f.random_number(digits=5))),
            total_amount=Decimal(str(self.f.random_number(digits=7))),
            digital_signature=self.f.text(max_nb_chars=100),
            status='draft',
            is_active=True
        )
        
    def test_second_invoice(self):
        self.assertEqual(self.object.seller, self.company)
        self.assertEqual(self.object.buyer, self.buyer)
        self.assertIsNotNone(self.object.total_amount)
        self.assertEqual(self.object.status, 'draft')
        self.assertTrue(self.object.is_active)
        self.assertEqual(str(self.object), self.object.invoice_number)
    
