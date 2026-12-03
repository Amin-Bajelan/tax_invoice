# src/apps/invoice_item/services/update_invoice_item.py

from src.apps.invoice_item.serializer.invoice_item import EditInvoiceItemSerializer, InvoiceItemSerializer
from src.apps.invoice_item.models import InvoiceItem
from src.static import SerializerErrors
from django.shortcuts import get_object_or_404
from django.utils.translation import gettext_lazy as _
from typing import Dict, Any, Tuple, Optional
import logging

logger = logging.getLogger(__name__)


def update_invoice_item_service(item_id: str, data: Dict[str, Any]) -> Tuple[bool, Optional[Dict[str, Any]], Dict[str, Any]]:
    """
    Update invoice item based on the provided data
    
    Args:
        item_id: Item UUID
        data: Dictionary containing item data to update
        
    Returns:
        tuple: (updated, item_data, errors)
    """
    errs = {}
    updated = False
    item_data = None
    
    try:
        item = get_object_or_404(InvoiceItem, id=item_id)
    except Exception as e:
        logger.error(f"Invoice item not found with ID: {item_id}")
        errs["errors"] = {"non_field_errors": [str(e)]}
        errs["error_types"] = ["INVOICE_ITEM_NOT_FOUND"]
        return updated, item_data, errs
    
    error_dict = SerializerErrors.InvoiceItem.errors
    serializer = EditInvoiceItemSerializer(
        instance=item,
        data=data,
        partial=True,
    )
    
    if serializer.is_valid():
        try:
            instance = serializer.save()
            updated = True
            item_data = InvoiceItemSerializer(instance=instance, many=False).data
            logger.info(f"Invoice item updated successfully with ID: {instance.id}")
        except Exception as e:
            logger.error(f"Error updating invoice item: {str(e)}")
            errs["errors"] = {"non_field_errors": [str(e)]}
            errs["error_types"] = ["UPDATE_INVOICE_ITEM_SERIALIZER_SAVE_ERROR"]
    else:
        errors = serializer.errors
        error_types = []
        
        for field in errors.keys():
            error_type = error_dict.get(
                field,
                _(f"INVOICE_ITEM_SERIALIZER_INVALID_{field.upper()}")
            )
            error_types.append(error_type)
            logger.warning(f"Validation error on field '{field}': {errors[field]}")
            
        errs["errors"] = errors
        errs["error_types"] = error_types
        
    return updated, item_data, errs