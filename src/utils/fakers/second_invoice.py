import factory
from factory.django import DjangoModelFactory
from faker import Faker
from decimal import Decimal
from uuid import uuid4
from src.apps.second_invoice.models.models import SecondInvoice

fake = Faker()

class SecondInvoiceFactory(DjangoModelFactory):
    class Meta:
        model = SecondInvoice
        django_get_or_create = ['invoice_number']
    
    id = factory.LazyFunction(uuid4)
    invoice_number = factory.Sequence(lambda n: f'SINV-{n:06d}')
    issue_datetime = factory.LazyFunction(lambda: fake.date_time_this_year())
    payment_method = factory.Iterator(['cash', 'credit', 'mixed'])
    tax_rate = factory.LazyAttribute(lambda o: Decimal(str(round(fake.random_number(digits=2), 2))))
    tax_amount = factory.LazyAttribute(lambda o: Decimal('0.00'))
    total_amount = factory.LazyAttribute(lambda o: Decimal(str(round(fake.random_number(digits=7), 2))))
    digital_signature = factory.LazyAttribute(lambda o: fake.text(max_nb_chars=100))
    status = factory.Iterator(['draft', 'sent', 'accepted', 'rejected', 'cancelled'])
    is_active = True