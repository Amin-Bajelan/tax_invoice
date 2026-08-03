# companies/factories.py

import factory
from django.utils import timezone


class CompanyFactory(factory.django.DjangoModelFactory):
    """
    Simple factory for creating Company instances for testing
    """
    
    class Meta:
        model = "companies.Company"
    owner = factory.SubFactory("authentication.factories.UserFactory")
    company_name = factory.Faker("company")
    national_id = factory.Faker("numerify", text="###########")
    economic_code = factory.Faker("numerify", text="############")
    address = factory.Faker("address")
    phone = factory.Faker("numerify", text="021########")
    postal_code = factory.Faker("numerify", text="##########")
    is_active = True
    created_at = factory.LazyFunction(timezone.now)
    updated_at = factory.LazyFunction(timezone.now)