from src.apps.buyer.models.models import Buyer

from typing import Union, Optional, List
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
    
    
def get_list_buyers_by_company_id(company_id: Union[str, UUID]) -> Optional[List[Buyer]]:

    if isinstance(company_id, str):
        try:
            company_id = UUID(company_id)
        except ValueError:
            return None

    try:
        return list(Buyer.objects.filter(
            company_id=company_id,
            is_active=True
        ))
    except Exception:
        return None 