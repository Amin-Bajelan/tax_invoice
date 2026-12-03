# src/apps/invoice_item/services/get_invoice_item.py

from src.apps.invoice_item.selector.get_invoice_item import (
    get_invoice_item_by_id,
    get_list_invoice_items_by_user_id
)
from src.apps.invoice_item.serializer.invoice_item import InvoiceItemSerializer
from typing import Union, Optional, List, Dict, Any
from uuid import UUID


def get_invoice_item_by_id_service(item_id: UUID) -> Optional[Dict[str, Any]]:
    item = get_invoice_item_by_id(invoice_item_id=item_id)
    if not item:
        return None
    return InvoiceItemSerializer(instance=item, many=False).data


def get_list_invoice_items_by_user_id_service(user_id: UUID) -> Optional[List[Dict[str, Any]]]:
    items = get_list_invoice_items_by_user_id(user_id=user_id)
    if not items:
        return None
    return InvoiceItemSerializer(instance=items, many=True).data