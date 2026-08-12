from src.apps.third_invoice.selector.get_third_invoice import (
    get_third_invoice_by_id,
    get_list_third_invoice_by_user_id
)
from src.apps.third_invoice.serializer.third_invoice import ThirdInvoiceGetSerializer


def get_third_invoice_by_id_service(third_invoice_id):
    """
    Get a single third invoice by ID
    """
    third_invoice = get_third_invoice_by_id(third_invoice_id=third_invoice_id)
    if not third_invoice:
        return None
    return ThirdInvoiceGetSerializer(instance=third_invoice, many=False).data


def get_list_third_invoice_by_user_id_service(user_id):
    """
    Get all third invoices for a specific user (as seller owner)
    """
    third_invoices = get_list_third_invoice_by_user_id(user_id=user_id)
    if not third_invoices:
        return None
    return ThirdInvoiceGetSerializer(instance=third_invoices, many=True).data