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
            return False

    try:
        second_invoice = SecondInvoice.objects.get(is_active=True, id=second_invoice_id)
        second_invoice.is_active = False
        second_invoice.save(update_fields=["is_active", "updated_at"])
        return True
    except SecondInvoice.DoesNotExist:
        return False

