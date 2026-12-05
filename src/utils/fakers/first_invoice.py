import factory
from decimal import Decimal
from django.utils import timezone

from src.apps.first_invoice.models.models import FirstInvoice
from src.utils.fakers.company import CompanyFactory
from src.utils.fakers.buyer import BuyerFactory


class FirstInvoiceFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = FirstInvoice

    seller = factory.SubFactory(CompanyFactory)
    buyer = factory.SubFactory(BuyerFactory)
    invoice_number = factory.Sequence(lambda n: f"FIRST-{n:08d}")
    issue_datetime = factory.LazyFunction(timezone.now)
    payment_method = "cash"
    cash_amount = Decimal("100.00")
    credit_amount = Decimal("0.00")
    tax_rate = Decimal("9.00")
    tax_amount = Decimal("9.00")
    toll_amount = Decimal("0.00")
    total_amount = Decimal("109.00")
    digital_signature = factory.Faker("sha256")
    status = "draft"
    is_active = True
