# src/apps/second_invoice/services/create_second_invoice.py

from src.apps.second_invoice.serializer.second_invoice import WriteSecondInvoiceSerializer, SecondInvoiceGetSerializer
from src.static import SerializerErrors
from typing import Dict, Any, Tuple, Optional


def create_second_invoice_service(data: Dict[str, Any]) -> Tuple[bool, Optional[Dict[str, Any]], Dict[str, Any]]:
    """
    Create second invoice based on the provided data
    
    Args:
        data: Dictionary containing invoice data
        
    Returns:
        tuple: (created, invoice_data, errors)
        - created: Boolean indicating if invoice was created
        - invoice_data: Serialized invoice data if created, None otherwise
        - errors: Dictionary containing validation errors
    """
    errs = {}
    created = False
    invoice_data = None

    error_dict = SerializerErrors.SecondInvoice.errors
    serializer = WriteSecondInvoiceSerializer(data=data)
    
    if serializer.is_valid():
        instance = serializer.save()
        created = True
        invoice_data = SecondInvoiceGetSerializer(instance=instance, many=False).data
    else:
        errors = serializer.errors
        error_types = []
        
        for field, field_errors in errors.items():
            # Get translated error message or use a fallback
            error_type = error_dict.get(field, f"INVALID_{field.upper()}")
            error_types.append(error_type)
            
        errs["errors"] = errors
        errs["error_types"] = error_types
        
    return created, invoice_data, errs