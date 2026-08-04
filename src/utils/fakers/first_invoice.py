import factory
from factory.django import DjangoModelFactory
from faker import Faker
from decimal import Decimal
from uuid import uuid4
from src.apps.first_invoice.models.models import FirstInvoice

fake = Faker()


class FirstInvoiceFactory(DjangoModelFactory):
    class Meta:
        model = FirstInvoice
        django_get_or_create = ['invoice_number']
    
    id = factory.LazyFunction(uuid4)
    invoice_number = factory.Sequence(lambda n: f'INV-{n:06d}')
    issue_datetime = factory.LazyFunction(lambda: fake.date_time_this_year())
    payment_method = factory.Iterator(['cash', 'credit', 'mixed'])
    cash_amount = factory.LazyAttribute(lambda o: Decimal('0.00'))
    credit_amount = factory.LazyAttribute(lambda o: Decimal('0.00'))
    tax_rate = factory.LazyAttribute(lambda o: Decimal(str(round(fake.random_number(digits=2), 2))))
    tax_amount = factory.LazyAttribute(lambda o: Decimal('0.00'))
    toll_amount = factory.LazyAttribute(lambda o: Decimal('0.00'))
    total_amount = factory.LazyAttribute(lambda o: Decimal(str(round(fake.random_number(digits=7), 2))))
    digital_signature = factory.LazyAttribute(lambda o: fake.text(max_nb_chars=100))
    status = factory.Iterator(['draft', 'sent', 'accepted', 'rejected', 'cancelled'])
    is_active = True