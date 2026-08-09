from src.apps.buyer.selector.get_buyer import get_buyer_by_id
from src.apps.buyer.serializers.buyer import BuyerSerializer
from typing import Optional, Dict, Any, Union
from uuid import UUID

def service_get_buyer_by_id(buyer_id: Union[str, UUID]) -> Optional[Dict[str, Any]]:

    buyer = get_buyer_by_id(buyer_id)
    if not buyer:
        return None
    
    serializer = BuyerSerializer(instance=buyer)
    return serializer.data