import factory
from factory.django import DjangoModelFactory
from django.utils import timezone
from decimal import Decimal
import random
from uuid import uuid4

from src.apps.first_invoice.models.models import FirstInvoice
from src.utils.fakers.company import CompanyFactory
from src.utils.fakers.buyer import BuyerFactory

from src.apps.first_invoice.models.first_invoice_item import FirstInvoiceItem
from src.utils.fakers.first_invoice import FirstInvoiceFactory



class FirstInvoiceFactory(DjangoModelFactory):
    """
    Factory for creating FirstInvoice instances for testing
    """
    class Meta:
        model = FirstInvoice
    id = factory.LazyFunction(uuid4)
    seller = factory.SubFactory(CompanyFactory)  #
    buyer = factory.SubFactory(BuyerFactory)     
    invoice_number = factory.Sequence(lambda n: f'INV-{n+1:06d}')
    issue_datetime = factory.LazyFunction(timezone.now)
    payment_method = factory.Iterator(
        ['cash', 'credit', 'mixed']
    )
    
    status = factory.Iterator(
        ['draft', 'sent', 'accepted', 'rejected', 'cancelled']
    )

    cash_amount = factory.LazyAttribute(
        lambda obj: Decimal(random.randint(0, 10000000)) / 100
    )
    
    credit_amount = factory.LazyAttribute(
        lambda obj: Decimal(random.randint(0, 50000000)) / 100
    )
    
    tax_rate = factory.LazyAttribute(
        lambda obj: Decimal(random.randint(0, 10))
    )
    
    toll_amount = factory.LazyAttribute(
        lambda obj: Decimal(random.randint(0, 500000)) / 100
    )
  
    total_amount = factory.LazyAttribute(
        lambda obj: (
            obj.cash_amount + 
            obj.credit_amount + 
            obj.toll_amount
        ) * (1 + obj.tax_rate / 100)
    )
    
    tax_amount = factory.LazyAttribute(
        lambda obj: obj.total_amount - (obj.cash_amount + obj.credit_amount + obj.toll_amount)
    )
 
    digital_signature = factory.LazyFunction(
        lambda: f'-----BEGIN SIGNATURE-----\n{random.randint(100000, 999999)}\n-----END SIGNATURE-----'
    )

    is_active = factory.Faker('boolean', chance_of_getting_true=90)

    created_at = factory.LazyFunction(timezone.now)
    updated_at = factory.LazyFunction(timezone.now)
    


class FirstInvoiceItemFactory(DjangoModelFactory):
    """
    Factory for creating FirstInvoiceItem instances for testing
    """
    
    class Meta:
        model = FirstInvoiceItem

    id = factory.LazyFunction(uuid4)

    invoice = factory.SubFactory(FirstInvoiceFactory)

    description = factory.Faker('sentence', nb_words=4)

    quantity = factory.LazyAttribute(
        lambda obj: Decimal(random.randint(1, 100))
    )

    unit = factory.Iterator(
        ['pcs', 'kg', 'm', 'm2', 'm3', 'L', 'box', 'set', 'hour', 'day', 'month']
    )

    unit_price = factory.LazyAttribute(
        lambda obj: Decimal(random.randint(1000, 1000000)) / 100
    )

    total_price = factory.LazyAttribute(
        lambda obj: obj.quantity * obj.unit_price
    )

    created_at = factory.LazyFunction(timezone.now)
    updated_at = factory.LazyFunction(timezone.now)
    