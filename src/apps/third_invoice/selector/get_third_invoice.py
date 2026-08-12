from src.apps.third_invoice.models.models import ThirdInvoice
from django.utils.translation import gettext_lazy as _
from uuid import UUID
from typing import Union, Optional, List


def get_third_invoice_by_id(third_invoice_id: Union[str, UUID]) -> Optional[ThirdInvoice]:
    if isinstance(third_invoice_id, str):
        try:
            third_invoice_id = UUID(third_invoice_id)
        except ValueError:
            return None
    
    try:
        return ThirdInvoice.objects.get(id=third_invoice_id, is_active=True)
    except ThirdInvoice.DoesNotExist:
        return None
    
    
def get_list_third_invoice_by_user_id(user_id: Union[str, UUID]) -> List[ThirdInvoice]:
    if isinstance(user_id, str):
        try:
            user_id = UUID(user_id)
        except ValueError:
            return []
    
    try:
        return list(
            ThirdInvoice.objects.select_related(
                'seller'
            ).filter(
                seller__owner_id=user_id,
                is_active=True
            ).order_by('-created_at')
        )
    except ThirdInvoice.DoesNotExist:
        return []

    