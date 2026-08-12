from src.apps.first_invoice.serializer.first_invoice import EditFirstInvoiceSerializer, FirstInvoiceSerializer
from src.apps.first_invoice.models import FirstInvoice
from src.static import SerializerErrors
from django.shortcuts import get_object_or_404
from django.utils.translation import gettext_lazy as _


def update_first_invoice_service(id, data):
    """
    Update first invoice based on the provided data
    
    Args:
        id: Invoice UUID
        data: Dictionary containing invoice data to update
        
    Returns:
        tuple: (updated, invoice_data, errors)
    """
    errs = {}
    updated = False
    invoice_data = None
    
    invoice = get_object_or_404(FirstInvoice, id=id)
    
    error_dict = SerializerErrors.FirstInvoice.errors
    serializer = EditFirstInvoiceSerializer(
        instance=invoice,
        data=data,
        partial=True,
    )
    
    if serializer.is_valid():
        instance = serializer.save()
        updated = True
        invoice_data = FirstInvoiceSerializer(instance=instance, many=False).data
    else:
        errors = serializer.errors
        error_types = []
        
        for field in errors.keys():
            error_type = error_dict.get(
                field,
                _(f"FIRST_INVOICE_SERIALIZER_INVALID_{field.upper()}")
            )
            error_types.append(error_type)
            
        errs["errors"] = errors
        errs["error_types"] = error_types
        
    return updated, invoice_data, errs