from src.apps.second_invoice.models.models import SecondInvoice

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

from typing import Union, Optional
from uuid import UUID



def get_second_invoice_by_id(second_invoice_id: Union[str, UUID]) -> Optional[SecondInvoice]:

    if isinstance(second_invoice_id, str):
        try:
            second_invoice_id = UUID(second_invoice_id)

        except ValueError:
            raise ValidationError(
                _("Invalid UUID format: %(value)s"),
                params={
                    "value": second_invoice_id
                },
                code="invalid_uuid"
            )


    try:
        return SecondInvoice.objects.get(
            id=second_invoice_id,
            is_active=True
        )

    except SecondInvoice.DoesNotExist:
        return None