from django.urls import path

from src.api.views.second_invoice import (
    SecondInvoiceAPIView,
    CreateSecondInvoiceAPIView,
    GetSecondInvoiceListAPIView,
)

second_invoice_urlpatterns = [
    path(
        "",
        GetSecondInvoiceListAPIView.as_view(),
        name="second-invoice-list",
    ),
    path(
        "create/",
        CreateSecondInvoiceAPIView.as_view(),
        name="create_second_invoice",
    ),
    path(
        "<uuid:id>/",
        SecondInvoiceAPIView.as_view(),
        name="second-invoice",
    ),
]