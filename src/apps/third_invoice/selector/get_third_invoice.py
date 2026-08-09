from src.apps.third_invoice.models.models import ThirdInvoice
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from uuid import UUID
from typing import Union, Optional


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