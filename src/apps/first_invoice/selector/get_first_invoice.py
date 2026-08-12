from typing import Optional, Union, List
from uuid import UUID

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

from src.apps.first_invoice.models import FirstInvoice


def get_first_invoice_by_id(invoice_id: Union[str, UUID]) -> Optional[FirstInvoice]:

    if isinstance(invoice_id, str):
        try:
            invoice_id = UUID(invoice_id)
        except ValueError:
            return None
    
    try:
        return FirstInvoice.objects.select_related(
            'seller', 
            'buyer'
        ).get(
            id=invoice_id,
            is_active=True
        )
    except FirstInvoice.DoesNotExist:
        return None
    

def get_list_first_invoice_by_owner_id(user_id: Union[str, UUID]) -> List[FirstInvoice]:

    if isinstance(user_id, str):
        try:
            user_id = UUID(user_id)
        except ValueError:
            return None
    
    try:
        return list(
            FirstInvoice.objects.select_related(
                'seller',
                'buyer'
            ).filter(
                seller__owner_id=user_id,  
                is_active=True
            ).order_by('-created_at')
        )
    except FirstInvoice.DoesNotExist:
        return None