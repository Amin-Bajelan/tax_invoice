from django.urls import path

from src.api.views.first_invoice import (
    FirstInvoiceAPIView,
    CreateFirstInvoiceAPIView,
    GetFirstInvoiceListAPIView,
)

first_invoice_urlpatterns = [
    path(
        "",
        GetFirstInvoiceListAPIView.as_view(),
        name="first-invoice-list",
    ),
    path(
        "create/",
        CreateFirstInvoiceAPIView.as_view(),
        name="create_first_invoice",
    ),
    path(
        "<uuid:id>/",
        FirstInvoiceAPIView.as_view(),
        name="first-invoice",
    ),
]