from src.apps.invoice_item.models.models import InvoiceItem
from uuid import UUID
from django.utils.translation import gettext_lazy as _
from django.core.exceptions import ValidationError
from typing import Union


def delete_invoice_item(invoice_item_id: Union[str, UUID]) -> bool:
    """
    Permanently delete an invoice item by ID (HARD DELETE).

    Warning: This action cannot be undone!
    """
    if isinstance(invoice_item_id, str):
        try:
            invoice_item_id = UUID(invoice_item_id)
        except ValueError:
            raise ValidationError(
                _("Invalid UUID format: %(value)s"),
                params={"value": invoice_item_id},
                code="invalid_uuid",
            )

    try:
        invoice_item = InvoiceItem.objects.get(id=invoice_item_id)
        invoice_item.delete()
        return True
    except InvoiceItem.DoesNotExist:
        return False

