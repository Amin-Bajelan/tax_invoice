from src.apps.first_invoice.models.models import FirstInvoice
from typing import Union
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from uuid import UUID


def delete_first_invoice(first_invoice_id: Union[str, UUID]) -> bool:
    """
    Soft-delete a first invoice by setting is_active=False.

    Warning: This action cannot be undone!
    """
    if isinstance(first_invoice_id, str):
        try:
            first_invoice_id = UUID(first_invoice_id)
        except ValueError:
            return False

    try:
        first_invoice = FirstInvoice.objects.get(is_active=True, id=first_invoice_id)
        first_invoice.is_active = False
        first_invoice.save(update_fields=["is_active", "updated_at"])
        return True
    except FirstInvoice.DoesNotExist:
        return False

