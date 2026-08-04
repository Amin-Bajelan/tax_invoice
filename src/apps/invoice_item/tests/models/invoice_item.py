from django.test import TestCase
from src.apps.invoice_item.models.models import InvoiceItem
from src.utils.fakers.first_invoice import FirstInvoiceFactory
from decimal import Decimal
from uuid import uuid4
from faker import Faker


class TestInvoiceItem(TestCase):
    def setUp(self):
        self.f = Faker()
        self.first_invoice = FirstInvoiceFactory()
        self.object = InvoiceItem.objects.create(
            id=uuid4(),
            first_invoice=self.first_invoice,
            description=self.f.sentence(nb_words=3),
            quantity=Decimal('5.00'),
            unit='pc',
            unit_price=Decimal('100.00'),
            total_price=Decimal('500.00')
        )

    
    def test_create_invoice_item(self):
        self.assertEqual(self.object.first_invoice, self.first_invoice)
        self.assertEqual(self.object.total_price, Decimal('500.00'))