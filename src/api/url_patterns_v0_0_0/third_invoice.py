from django.urls import path

from src.api.views.thrid_invoice import (
    ThirdInvoiceAPIView,
    CreateThirdInvoiceAPIView,
    GetThirdInvoiceListAPIView,
)

third_invoice_urlpatterns = [
    path(
        "",
        GetThirdInvoiceListAPIView.as_view(),
        name="third-invoice-list",
    ),
    path(
        "create/",
        CreateThirdInvoiceAPIView.as_view(),
        name="create_third_invoice",
    ),
    path(
        "<uuid:id>/",
        ThirdInvoiceAPIView.as_view(),
        name="third-invoice",
    ),
]