from src.apps.second_invoice.selector.delete_second_invoice import delete_second_invoice
from typing import Optional
from uuid import UUID


def delete_second_invoice_service(second_invoice_id: UUID) -> Optional[bool]:

    deleted = delete_second_invoice(second_invoice_id=second_invoice_id)
    return deleted