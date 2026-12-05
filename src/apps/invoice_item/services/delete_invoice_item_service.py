# src/apps/invoice_item/services/delete_invoice_item.py

from src.apps.invoice_item.selector.delete_invoice_item import delete_invoice_item
from typing import Optional
from uuid import UUID


def delete_invoice_item_service(item_id: UUID) -> Optional[bool]:
    deleted = delete_invoice_item(invoice_item_id=item_id)
    return deleted