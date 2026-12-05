import factory
from decimal import Decimal

from src.apps.invoice_item.models.models import InvoiceItem
from src.utils.fakers.first_invoice import FirstInvoiceFactory


class InvoiceItemFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = InvoiceItem

    first_invoice = factory.SubFactory(FirstInvoiceFactory)
    second_invoice = None
    description = factory.Faker("sentence", nb_words=4)
    quantity = Decimal("2.00")
    unit = "pc"
    unit_price = Decimal("50.00")
    total_price = Decimal("100.00")
