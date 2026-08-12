from src.apps.first_invoice.selector.get_first_invoice import (
    get_first_invoice_by_id,
    get_list_first_invoice_by_owner_id
)
from src.apps.first_invoice.serializer.first_invoice import FirstInvoiceSerializer


def get_first_invoice_by_id_service(invoice_id):

    invoice = get_first_invoice_by_id(invoice_id=invoice_id)
    if not invoice:
        return None
    return FirstInvoiceSerializer(instance=invoice, many=False).data


def get_list_first_invoice_by_user_id_service(user_id):

    invoices = get_list_first_invoice_by_owner_id(user_id=user_id)
    if not invoices:
        return None
    return FirstInvoiceSerializer(instance=invoices, many=True).data