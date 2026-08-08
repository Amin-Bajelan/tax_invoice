from src.apps.second_invoice.models.models import SecondInvoice
from typing import Union
from uuid import UUID

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _


def delete_second_invoice(second_invoice_id: Union[str, UUID]) -> bool:

    if isinstance(second_invoice_id, str):
        try:
            second_invoice_id = UUID(second_invoice_id)
        except ValueError:
            raise ValidationError(
                _("Invalid UUID format: %(value)s"),
                params={"value": second_invoice_id},
                code="invalid_uuid",
            )

    try:
        second_invoice = SecondInvoice.objects.get(id=second_invoice_id)
        second_invoice.delete()
        return True
    except SecondInvoice.DoesNotExist:
        return False

