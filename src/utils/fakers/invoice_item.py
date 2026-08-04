import factory
from factory.django import DjangoModelFactory
from faker import Faker
from decimal import Decimal
from uuid import uuid4
from src.apps.invoice_item.models.models import InvoiceItem

fake = Faker()


class InvoiceItemFactory(DjangoModelFactory):
    class Meta:
        model = InvoiceItem
    
    id = factory.LazyFunction(uuid4)
    first_invoice = None
    second_invoice = None
    description = factory.LazyAttribute(lambda o: fake.sentence(nb_words=3))
    quantity = factory.LazyAttribute(lambda o: Decimal(str(round(fake.random_number(digits=2), 2))))
    unit = factory.Iterator(['kg', 'm', 'pc', 'box', 'liter', 'set', 'hour', 'day'])
    unit_price = factory.LazyAttribute(lambda o: Decimal(str(round(fake.random_number(digits=5), 2))))
    total_price = factory.LazyAttribute(lambda o: Decimal(str(round(fake.random_number(digits=6), 2))))
    
    @factory.post_generation
    def set_total_price(self, create, extracted, **kwargs):
        if self.quantity and self.unit_price:
            self.total_price = self.quantity * self.unit_price