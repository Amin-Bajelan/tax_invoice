from src.apps.second_invoice.models.models import SecondInvoice

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

from typing import Union, Optional, List
from uuid import UUID



def get_second_invoice_by_id(second_invoice_id: Union[str, UUID]) -> Optional[SecondInvoice]:

    if isinstance(second_invoice_id, str):
        try:
            second_invoice_id = UUID(second_invoice_id)

        except ValueError:
            return None


    try:
        return SecondInvoice.objects.get(
            id=second_invoice_id,
            is_active=True
        )

    except SecondInvoice.DoesNotExist:
        return None
    

def get_list_second_invoice_by_user_id(user_id: Union[str, UUID]) -> List[SecondInvoice]:

    if isinstance(user_id, str):
        try:
            user_id = UUID(user_id)
        except ValueError:
            return []
    
    try:
        return list(
            SecondInvoice.objects.select_related(
                'seller',
                'buyer'
            ).filter(
                seller__owner_id=user_id,
                is_active=True
            ).order_by('-created_at')
        )
    except SecondInvoice.DoesNotExist:
        return []    