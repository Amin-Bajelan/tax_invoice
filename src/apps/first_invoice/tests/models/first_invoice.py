from django.test import TestCase
from src.utils.fakers.company import CompanyFactory
from src.utils.fakers.buyer import BuyerFactory
from decimal import Decimal
from uuid import uuid4
from faker import Faker
from src.apps.first_invoice.models.models import FirstInvoice


class TestFirstInvoice(TestCase):
    
    def setUp(self):
        self.f = Faker()
        self.company = CompanyFactory()
        self.buyer = BuyerFactory()
        
        self.object = FirstInvoice.objects.create(
            id=uuid4(),
            seller=self.company,
            buyer=self.buyer,
            invoice_number=f'INV-{self.f.random_number(digits=6)}',
            issue_datetime=self.f.date_time_this_year(),
            payment_method=self.f.random_element(['cash', 'credit', 'mixed']),
            cash_amount=Decimal(str(self.f.random_number(digits=5))),
            credit_amount=Decimal(str(self.f.random_number(digits=5))),
            tax_rate=Decimal(str(round(self.f.random_number(digits=2), 2))),
            tax_amount=Decimal(str(self.f.random_number(digits=5))),
            toll_amount=Decimal(str(self.f.random_number(digits=5))),
            total_amount=Decimal(str(self.f.random_number(digits=7))),
            digital_signature=self.f.text(max_nb_chars=100),
            status=self.f.random_element(['draft', 'sent', 'accepted', 'rejected', 'cancelled']),
            is_active=self.f.boolean()
        )from django.test import TestCase
from src.utils.fakers.company import CompanyFactory
from src.utils.fakers.buyer import BuyerFactory
from decimal import Decimal
from uuid import uuid4
from faker import Faker
from src.apps.first_invoice.models.models import FirstInvoice


class TestFirstInvoice(TestCase):
    
    def setUp(self):
        self.f = Faker()
        self.company = CompanyFactory()
        self.buyer = BuyerFactory()
        
        self.object = FirstInvoice.objects.create(
            id=uuid4(),
            seller=self.company,
            buyer=self.buyer,
            invoice_number=f'INV-{self.f.random_number(digits=6)}',
            issue_datetime=self.f.date_time_this_year(),
            payment_method=self.f.random_element(['cash', 'credit', 'mixed']),
            cash_amount=Decimal(str(self.f.random_number(digits=5))),
            credit_amount=Decimal(str(self.f.random_number(digits=5))),
            tax_rate=Decimal(str(round(self.f.random_number(digits=2), 2))),
            tax_amount=Decimal(str(self.f.random_number(digits=5))),
            toll_amount=Decimal(str(self.f.random_number(digits=5))),
            total_amount=Decimal(str(self.f.random_number(digits=7))),
            digital_signature=self.f.text(max_nb_chars=100),
            status=self.f.random_element(['draft', 'sent', 'accepted', 'rejected', 'cancelled']),
            is_active=self.f.boolean()
        )
        
    def test_first_invoice_creation(self):
        self.assertEqual(self.object.seller, self.company)
        self.assertEqual(self.object.buyer, self.buyer)
        self.assertIsNotNone(self.object.total_amount)
        self.assertIsNotNone(self.object.status)
        self.assertEqual(str(self.object), self.object.invoice_number)
        
    def test_first_invoice_creation(self):
        self.assertEqual(self.object.seller, self.company)
        self.assertEqual(self.object.buyer, self.buyer)
        self.assertIsNotNone(self.object.total_amount)
        self.assertIsNotNone(self.object.status)
        self.assertEqual(str(self.object), self.object.invoice_number)