from typing import Optional, Union, List
from uuid import UUID

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from django.db.models import Q

from src.apps.invoice_item.models.models import InvoiceItem


def get_invoice_item_by_id(invoice_item_id: Union[str, UUID]) -> Optional[InvoiceItem]:

    if isinstance(invoice_item_id, str):
        try:
            invoice_item_id = UUID(invoice_item_id)
        except ValueError:
            return None
    
    # Get with optimization
    try:
        return InvoiceItem.objects.select_related(
            'first_invoice', 
            'second_invoice'
        ).get(id=invoice_item_id)
    except InvoiceItem.DoesNotExist:
        return None


def get_list_invoice_items_by_user_id(user_id: Union[str, UUID]) -> List[InvoiceItem]:
    """
    Get all invoice items for a specific user (as seller owner)
    """
    if isinstance(user_id, str):
        try:
            user_id = UUID(user_id)
        except ValueError:
            return []
    
    try:
        return list(
            InvoiceItem.objects.select_related(
                'first_invoice',
                'second_invoice'
            ).filter(
                Q(first_invoice__seller__owner_id=user_id) |
                Q(second_invoice__seller__owner_id=user_id)
            ).order_by('-created_at')
        )
    except InvoiceItem.DoesNotExist:
        return []