import factory
from django.utils import timezone

from src.apps.company.models.models import Company
from src.utils.fakers.user import UserFactory


class CompanyFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Company

    owner = factory.SubFactory(UserFactory)
    company_name = factory.Faker("company")
    national_id = factory.Sequence(lambda n: f"{n % 10**11:011d}")
    economic_code = factory.Sequence(lambda n: f"{n % 10**12:012d}")
    address = factory.Faker("address")
    phone = factory.Sequence(lambda n: f"021{n % 10**8:08d}")
    postal_code = factory.Sequence(lambda n: f"{n % 10**10:010d}")
    is_active = True
