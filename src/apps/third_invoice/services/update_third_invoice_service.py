from src.apps.third_invoice.serializer.third_invoice import EditThirdInvoiceSerializer, ThirdInvoiceSerializer
from src.apps.third_invoice.models.models import ThirdInvoice
from src.static import SerializerErrors
from django.shortcuts import get_object_or_404
from django.utils.translation import gettext_lazy as _


def update_third_invoice_service(id, data):
    """
    Update third invoice based on the provided data
    
    Args:
        id: Invoice UUID
        data: Dictionary containing invoice data to update
        
    Returns:
        tuple: (updated, invoice_data, errors)
    """
    errs = {}
    updated = False
    invoice_data = None
    
    invoice = get_object_or_404(ThirdInvoice, id=id, is_active=True)
    
    error_dict = SerializerErrors.ThirdInvoice.errors
    serializer = EditThirdInvoiceSerializer(
        instance=invoice,
        data=data,
        partial=True,
    )
    
    if serializer.is_valid():
        instance = serializer.save()
        updated = True
        invoice_data = ThirdInvoiceSerializer(instance=instance, many=False).data
    else:
        errors = serializer.errors
        error_types = []
        
        for field in errors.keys():
            error_type = error_dict.get(
                field,
                _(f"THIRD_INVOICE_SERIALIZER_INVALID_{field.upper()}")
            )
            error_types.append(error_type)
            
        errs["errors"] = errors
        errs["error_types"] = error_types
        
    return updated, invoice_data, errs