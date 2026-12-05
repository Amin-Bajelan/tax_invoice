from src.apps.second_invoice.selector.get_second_invoice import (
    get_second_invoice_by_id as select_second_invoice_by_id,
    get_list_second_invoice_by_user_id
)
from src.apps.second_invoice.serializer.second_invoice import SecondInvoiceGetSerializer
from typing import Union, Optional, List, Dict, Any
from uuid import UUID


def get_second_invoice_by_id_service(second_invoice_id: UUID) -> Optional[Dict[str, Any]]:
    
    second_invoice = select_second_invoice_by_id(second_invoice_id=second_invoice_id)
    if not second_invoice:
        return None
    return SecondInvoiceGetSerializer(instance=second_invoice, many=False).data


def get_list_second_invoice_by_user_id_service(user_id: UUID) -> Optional[List[Dict[str, Any]]]:

    second_invoices = get_list_second_invoice_by_user_id(user_id=user_id)
    if not second_invoices:
        return None
    return SecondInvoiceGetSerializer(instance=second_invoices, many=True).data