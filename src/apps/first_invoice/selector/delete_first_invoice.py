from src.apps.first_invoice.models.models import FirstInvoice
from typing import Union
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from uuid import UUID


def delete_first_invoice(first_invoice_id: Union[str, UUID]) -> bool:
    """
    Permanently delete a first invoice by ID (HARD DELETE).

    Warning: This action cannot be undone!
    """
    if isinstance(first_invoice_id, str):
        try:
            first_invoice_id = UUID(first_invoice_id)
        except ValueError:
            raise ValidationError(
                _("Invalid UUID format: %(value)s"),
                params={"value": first_invoice_id},
                code="invalid_uuid",
            )

    try:
        first_invoice = FirstInvoice.objects.get(id=first_invoice_id)
        first_invoice.delete()
        return True
    except FirstInvoice.DoesNotExist:
        return False

