from src.apps.buyer.serializers.buyer import BuyerSerializer, WriteBuyerSerializer
from src.static import SerializerErrors
from typing import Tuple, Optional, Dict, Any


def create_buyer_service(data: Dict[str, Any],) -> Tuple[bool, Optional[Dict[str, Any]], Dict[str, Any]]:

    errors = {}
    error_types = {}
    error_dict = SerializerErrors.Buyer.errors

    serializer = WriteBuyerSerializer(data=data)

    if not serializer.is_valid():
        serializer_errors = serializer.errors
        error_types = [
            error_dict.get(field, f"INVALID_{field.upper()}")
            for field in serializer_errors
        ]

        errors["errors"] = serializer_errors
        errors["error_types"] = error_types

        return False, None, errors

    try:
        instance = serializer.save()

    except Exception as e:
        errors["errors"] = {
            "non_field_errors": [str(e)]
        }
        errors["error_types"] = [
            "CREATE_BUYER_SERIALIZER_SAVE_ERROR"
        ]

        return False, None, errors

    buyer_data = BuyerSerializer(instance=instance).data

    return True, buyer_data, {}