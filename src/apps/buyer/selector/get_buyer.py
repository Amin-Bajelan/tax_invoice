from src.apps.buyer.models.models import Buyer

from typing import Union, Optional
from uuid import UUID

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _



def get_buyer_by_id(buyer_id: Union[str, UUID]) -> Optional[Buyer]:

    if isinstance(buyer_id, str):
        try:
            buyer_id = UUID(buyer_id)
        except ValueError:
            return None

    try:
        return Buyer.objects.get(
            id=buyer_id,
            is_active=True
        )
    except Buyer.DoesNotExist:
        return None