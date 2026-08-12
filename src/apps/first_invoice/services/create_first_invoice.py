from src.apps.first_invoice.serializer.first_invoice import WriteFirstInvoiceSerializer, FirstInvoiceSerializer
from src.static import SerializerErrors


def create_first_invoice_service(data):
    """
    Create first invoice based on the provided data
    
    Args:
        data: Dictionary containing invoice data
        
    Returns:
        tuple: (created, invoice_data, errors)
    """
    errs = {}
    created = False
    invoice_data = None

    error_dict = SerializerErrors.CreateFirstInvoice.errors
    serializer = WriteFirstInvoiceSerializer(data=data)
    
    if serializer.is_valid():
        instance = serializer.save()
        created = True
        invoice_data = FirstInvoiceSerializer(instance=instance, many=False).data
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