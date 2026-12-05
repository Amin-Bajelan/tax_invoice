import factory
from django.utils import timezone

from src.apps.third_invoice.models.models import ThirdInvoice
from src.utils.fakers.company import CompanyFactory


class ThirdInvoiceFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = ThirdInvoice

    seller = factory.SubFactory(CompanyFactory)
    terminal_number = factory.Sequence(lambda n: f"TERM-{n:06d}")
    invoice_number = factory.Sequence(lambda n: f"THIRD-{n:08d}")
    transaction_datetime = factory.LazyFunction(timezone.now)
    tracking_code = factory.Sequence(lambda n: f"TRACK-{n:010d}")
    total_amount = "109.00"
    buyer_card_last_four = factory.Sequence(lambda n: f"{n % 10000:04d}")
    digital_signature = factory.Faker("sha256")
    status = "draft"
    is_active = True
