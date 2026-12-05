from src.apps.third_invoice.models.models import ThirdInvoice
from uuid import UUID
from typing import Union, Optional
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _


def delete_third_invoice_by_id(third_invoice_id: Union[str, UUID]) -> Optional[bool]:
    if isinstance(third_invoice_id, str):
        try:
            third_invoice_id = UUID(third_invoice_id)
        except ValueError:
            return False
    
    try:
        my_object = ThirdInvoice.objects.get(is_active=True, id=third_invoice_id)
        my_object.is_active = False
        my_object.save(update_fields=["is_active", "updated_at"])  
        return True
    except ThirdInvoice.DoesNotExist:
        return False