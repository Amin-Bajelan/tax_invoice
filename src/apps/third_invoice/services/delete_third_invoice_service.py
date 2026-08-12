from src.apps.third_invoice.selector.delete_third_invoice import delete_third_invoice_by_id
from typing import Union, Optional
from uuid import UUID


def delete_third_invoice_service(third_invoice_id: Union[UUID])->Optional[bool]:
    deleted = delete_third_invoice_by_id(third_invoice_id=third_invoice_id)
    return deleted