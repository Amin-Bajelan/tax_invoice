# buyers/factories.py

import factory
from django.utils import timezone


class BuyerFactory(factory.django.DjangoModelFactory):
    """
    Simple factory for creating Buyer instances for testing
    """
    
    class Meta:
        model = "buyers.Buyer"
    company = factory.SubFactory("companies.factories.CompanyFactory")
    name = factory.Faker("name")
    national_id = factory.Faker("numerify", text="###########")  
    economic_code = factory.Faker("numerify", text="############") 
    address = factory.Faker("address")
    phone = factory.Faker("numerify", text="09#########")
    postal_code = factory.Faker("numerify", text="##########") 
    is_active = True
    created_at = factory.LazyFunction(timezone.now)
    updated_at = factory.LazyFunction(timezone.now)