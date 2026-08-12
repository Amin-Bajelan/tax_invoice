from src.apps.buyer.serializers.buyer import WriteBuyerSerializer, BuyerSerializer
from src.apps.buyer.models import Buyer
from src.static import SerializerErrors
from django.shortcuts import get_object_or_404
from django.utils.translation import gettext_lazy as _


def update_buyer_service(id, data):
    """
    Update buyer based on the provided data
    
    Returns:
        tuple: (updated, buyer_data, errors)
    """
    errs = {}
    updated = False
    buyer_data = None
    
    buyer = get_object_or_404(Buyer, id=id)
    
    error_dict = SerializerErrors.Buyer.errors
    serializer = WriteBuyerSerializer(
        instance=buyer,
        data=data,
        partial=True,
    )
    
    if serializer.is_valid():
        instance = serializer.save()
        updated = True
        buyer_data = BuyerSerializer(instance=instance, many=False).data
    else:
        errors = serializer.errors
        error_types = []
        
        for field in errors.keys():
            error_type = error_dict.get(
                field,
                _(f"BUYER_SERIALIZER_INVALID_{field.upper()}")
            )
            error_types.append(error_type)
            
        errs["errors"] = errors
        errs["error_types"] = error_types
        
    return updated, buyer_data, errs