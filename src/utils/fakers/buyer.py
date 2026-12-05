import factory
from django.utils import timezone

from src.apps.buyer.models.models import Buyer
from src.utils.fakers.company import CompanyFactory


class BuyerFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Buyer

    company = factory.SubFactory(CompanyFactory)
    name = factory.Faker("name")
    national_id = factory.Sequence(lambda n: f"{n % 10**11:011d}")
    economic_code = factory.Sequence(lambda n: f"{n % 10**12:012d}")
    address = factory.Faker("address")
    phone = factory.Sequence(lambda n: f"09{n % 10**9:09d}")
    postal_code = factory.Sequence(lambda n: f"{n % 10**10:010d}")
    is_active = True
