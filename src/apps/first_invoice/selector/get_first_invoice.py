from typing import Optional, Union
from uuid import UUID

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

from src.apps.first_invoice.models.models import FirstInvoice


def get_first_invoice_by_id(invoice_id: Union[str, UUID]) -> Optional[FirstInvoice]:

    # Validate and convert UUID
    if isinstance(invoice_id, str):
        try:
            invoice_id = UUID(invoice_id)
        except ValueError:
            raise ValidationError(
                _("Invalid UUID format: %(value)s"),
                params={"value": invoice_id},
                code="invalid_uuid"
            )
    
    # Get with optimization (select_related for foreign keys)
    try:
        return FirstInvoice.objects.select_related(
            'seller', 
            'buyer'
        ).get(
            id=invoice_id,
            is_active=True  # Only return active invoices
        )
    except FirstInvoice.DoesNotExist:
        return None