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
        my_object = ThirdInvoice.objects.get(id=third_invoice_id)
        my_object.delete()  
        return True
    except ThirdInvoice.DoesNotExist:
        return False