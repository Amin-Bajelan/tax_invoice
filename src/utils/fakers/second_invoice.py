import factory
from decimal import Decimal
from django.utils import timezone

from src.apps.second_invoice.models.models import SecondInvoice
from src.utils.fakers.company import CompanyFactory
from src.utils.fakers.buyer import BuyerFactory


class SecondInvoiceFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = SecondInvoice

    seller = factory.SubFactory(CompanyFactory)
    buyer = factory.SubFactory(BuyerFactory)
    invoice_number = factory.Sequence(lambda n: f"SECOND-{n:08d}")
    issue_datetime = factory.LazyFunction(timezone.now)
    payment_method = "cash"
    tax_rate = Decimal("9.00")
    tax_amount = Decimal("9.00")
    total_amount = Decimal("109.00")
    digital_signature = factory.Faker("sha256")
    status = "draft"
    is_active = True
