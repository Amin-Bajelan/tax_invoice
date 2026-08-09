import factory
from factory.django import DjangoModelFactory
from uuid import uuid4
from datetime import datetime, timedelta
import random

from src.apps.third_invoice.models.models import ThirdInvoice
from src.utils.fakers.company import CompanyFactory


class ThirdInvoiceFactory(DjangoModelFactory):
    class Meta:
        model = ThirdInvoice

    id = factory.LazyFunction(uuid4)
    seller = factory.SubFactory(CompanyFactory)
    terminal_number = factory.Sequence(lambda n: f"TERM-{n:06d}")
    
    invoice_number = factory.LazyFunction(
        lambda: f"INV-{datetime.now().strftime('%Y%m%d%H%M%S')}-{uuid4().hex[:6]}"
    )
    
    transaction_datetime = factory.LazyFunction(
        lambda: datetime.now() - timedelta(days=random.randint(1, 60))
    )
    
    tracking_code = factory.LazyFunction(
        lambda: f"TRK-{uuid4().hex[:8]}"
    )
    
    total_amount = factory.LazyFunction(
        lambda: round(random.uniform(1000, 10000000), 2)
    )
    
    buyer_card_last_four = factory.LazyFunction(
        lambda: f"{random.randint(0, 9999):04d}"
    )
    
    digital_signature = factory.LazyFunction(
        lambda: f"SIG-{uuid4().hex[:16]}"
    )
    
    status = factory.Iterator(['draft', 'sent', 'accepted', 'rejected', 'cancelled'])
    is_active = True