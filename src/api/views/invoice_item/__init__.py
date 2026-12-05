from src.api.views.invoice_item.get_invoice_item import GetInvoiceItemAPIView
from src.api.views.invoice_item.get_list_invoice_item import GetInvoiceItemListAPIView
from src.api.views.invoice_item.delete_invoice_item import DeleteInvoiceItemAPIView
from src.api.views.invoice_item.update_invoice_item import UpdateInvoiceItemAPIView
from src.api.views.invoice_item.create_invoice_item import CreateInvoiceItemAPIView

class InvoiceItemAPIView(DeleteInvoiceItemAPIView, UpdateInvoiceItemAPIView, GetInvoiceItemAPIView):
    pass