from src.apps.first_invoice.selector.delete_first_invoice import delete_first_invoice
from typing import Union, Optional
from uuid import UUID


def delete_first_invoice_service(first_invoice_id: UUID[UUID]):
    deleteed = delete_first_invoice(first_invoice_id=first_invoice_id)
    return deleteed

