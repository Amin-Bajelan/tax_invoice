from src.apps.buyer.selector.get_buyer import get_buyer_by_id, get_list_buyers_by_company_id
from src.apps.buyer.serializers.buyer import BuyerSerializer
from typing import Optional, Dict, Any, Union, List
from uuid import UUID


def get_buyer_by_id_service(buyer_id: Union[str, UUID]) -> Optional[Dict[str, Any]]:
    """
    Service to get a single buyer by ID
    """
    buyer = get_buyer_by_id(buyer_id)
    if not buyer:
        return None
    
    serializer = BuyerSerializer(instance=buyer)
    return serializer.data


def get_list_buyers_by_company_id_service(company_id: Union[str, UUID]) -> Optional[List[Dict[str, Any]]]:
    """
    Service to get list of buyers by company ID
    """
    buyers = get_list_buyers_by_company_id(company_id=company_id)
    if not buyers:
        return None
    
    serializer = BuyerSerializer(instance=buyers, many=True)
    return serializer.data 