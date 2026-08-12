from src.apps.buyer.selector.delete_buyer import delete_buyer_by_id
from typing import Union,Optional
from uuid import UUID


def delete_buyer_by_id_service(buyer_id: Union[str,UUID])->Optional[bool]:
    deleted = delete_buyer_by_id(buyer_id=buyer_id)
    return deleted

