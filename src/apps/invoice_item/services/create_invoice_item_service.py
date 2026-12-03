# src/apps/invoice_item/services/create_invoice_item.py

from src.apps.invoice_item.serializer.invoice_item import WriteInvoiceItemSerializer, InvoiceItemSerializer
from src.static import SerializerErrors
from typing import Dict, Any, Tuple, Optional


def create_invoice_item_service(data: Dict[str, Any]) -> Tuple[bool, Optional[Dict[str, Any]], Dict[str, Any]]:
    """
    Create invoice item based on the provided data
    
    Args:
        data: Dictionary containing item data
        
    Returns:
        tuple: (created, item_data, errors)
    """
    errs = {}
    created = False
    item_data = None

    error_dict = SerializerErrors.InvoiceItem.errors
    serializer = WriteInvoiceItemSerializer(data=data)
    
    if serializer.is_valid():
        instance = serializer.save()
        created = True
        item_data = InvoiceItemSerializer(instance=instance, many=False).data
    else:
        errors = serializer.errors
        error_types = []
        
        for field, field_errors in errors.items():
            error_type = error_dict.get(field, f"INVALID_{field.upper()}")
            error_types.append(error_type)
            
        errs["errors"] = errors
        errs["error_types"] = error_types
        
    return created, item_data, errs