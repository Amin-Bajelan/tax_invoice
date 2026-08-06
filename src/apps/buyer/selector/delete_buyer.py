from src.apps.buyer.models.models import Buyer
from typing import Union
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from uuid import UUID


def delete_buyer_by_id(buyer_id: Union[str, UUID]) -> bool:
    """
    Permanently delete a buyer by ID (HARD DELETE)
    
    Warning: This action cannot be undone!
    """
    if isinstance(buyer_id, str):
        try:
            buyer_id = UUID(buyer_id)
        except ValueError:
            raise ValidationError(
                _("Invalid UUID format: %(value)s"),
                params={"value": buyer_id},
                code="invalid_uuid"
            )
    
    try:
        buyer = Buyer.objects.get(id=buyer_id)
        buyer.delete() 
        return True
    except Buyer.DoesNotExist:
        return False