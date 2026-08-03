import factory
from factory.django import DjangoModelFactory
from django.utils import timezone
from decimal import Decimal
import random
from uuid import uuid4


from src.apps.first_invoice.models.first_invoice_item import FirstInvoiceItem
from src.utils.fakers.first_invoice import FirstInvoiceFactory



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
