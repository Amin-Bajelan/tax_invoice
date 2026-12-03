from django.urls import path

from src.api.views.invoice_item import (
    InvoiceItemAPIView,
    CreateInvoiceItemAPIView,
    GetInvoiceItemListAPIView,
)

invoice_item_urlpatterns = [
    path(
        "",
        GetInvoiceItemListAPIView.as_view(),
        name="invoice-item-list",
    ),
    path(
        "create/",
        CreateInvoiceItemAPIView.as_view(),
        name="create_invoice_item",
    ),
    path(
        "<uuid:id>/",
        InvoiceItemAPIView.as_view(),
        name="invoice-item",
    ),
]