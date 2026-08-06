from typing import Optional, Union
from uuid import UUID

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

from src.apps.invoice_item.models.models import InvoiceItem


def get_invoice_item_by_id(invoice_item_id: Union[str, UUID]) -> Optional[InvoiceItem]:

    if isinstance(invoice_item_id, str):
        try:
            invoice_item_id = UUID(invoice_item_id)
        except ValueError:
            raise ValidationError(
                _("Invalid UUID format: %(value)s"),
                params={"value": invoice_item_id},
                code="invalid_uuid"
            )
    
    # Get with optimization
    try:
        return InvoiceItem.objects.select_related(
            'first_invoice', 
            'second_invoice'
        ).get(id=invoice_item_id)
    except InvoiceItem.DoesNotExist:
        return None