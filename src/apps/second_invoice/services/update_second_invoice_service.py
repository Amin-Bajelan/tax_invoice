from src.apps.second_invoice.serializer.second_invoice import EditSecondInvoiceSerializer, SecondInvoiceGetSerializer
from src.apps.second_invoice.models.models import SecondInvoice
from src.static import SerializerErrors
from django.shortcuts import get_object_or_404
from django.utils.translation import gettext_lazy as _
from typing import Dict, Any, Tuple, Optional
import logging

logger = logging.getLogger(__name__)


def update_second_invoice_service(invoice_id: str, data: Dict[str, Any]) -> Tuple[bool, Optional[Dict[str, Any]], Dict[str, Any]]:
    """
    Update second invoice based on the provided data
    
    Args:
        invoice_id: Invoice UUID
        data: Dictionary containing invoice data to update
        
    Returns:
        tuple: (updated, invoice_data, errors)
        - updated: Boolean indicating if invoice was updated
        - invoice_data: Serialized invoice data if updated, None otherwise
        - errors: Dictionary containing validation errors
    """
    errs = {}
    updated = False
    invoice_data = None
    
    try:
        invoice = get_object_or_404(SecondInvoice, id=invoice_id, is_active=True)
    except Exception as e:
        logger.error(f"Second invoice not found with ID: {invoice_id}")
        errs["errors"] = {"non_field_errors": [str(e)]}
        errs["error_types"] = ["SECOND_INVOICE_NOT_FOUND"]
        return updated, invoice_data, errs
    
    error_dict = SerializerErrors.EditSecondInvoice.errors
    serializer = EditSecondInvoiceSerializer(
        instance=invoice,
        data=data,
        partial=True,
    )
    
    if serializer.is_valid():
        try:
            instance = serializer.save()
            updated = True
            invoice_data = SecondInvoiceGetSerializer(instance=instance, many=False).data
            logger.info(f"Second invoice updated successfully with ID: {instance.id}")
        except Exception as e:
            logger.error(f"Error updating second invoice: {str(e)}")
            errs["errors"] = {"non_field_errors": [str(e)]}
            errs["error_types"] = ["UPDATE_SECOND_INVOICE_SERIALIZER_SAVE_ERROR"]
    else:
        errors = serializer.errors
        error_types = []
        
        for field in errors.keys():
            error_type = error_dict.get(
                field,
                _(f"SECOND_INVOICE_SERIALIZER_INVALID_{field.upper()}")
            )
            error_types.append(error_type)
            logger.warning(f"Validation error on field '{field}': {errors[field]}")
            
        errs["errors"] = errors
        errs["error_types"] = error_types
        
    return updated, invoice_data, errs