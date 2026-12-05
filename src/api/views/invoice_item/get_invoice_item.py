from django.utils.translation import gettext_lazy as _
from rest_framework import status
from src.api.views.permissions import IsInvoiceItemOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.invoice_item.services import (
    get_invoice_item_by_id_service,
)
from src.static import ErrorEnum
from src.utils.exceptions import NotFoundException


class GetInvoiceItemAPIView(APIView):
    permission_classes = [IsInvoiceItemOwner]

    def get(self, request, *args, **kwargs):
        invoice_item_id = kwargs.get("id")


        invoice_item = get_invoice_item_by_id_service(
            invoice_item_id
        )

        if not invoice_item:
            raise NotFoundException(
                error_type=[
                    ErrorEnum.InvoiceItem.INVOICE_ITEM_NOT_FOUND
                ],
                message={
                    "error": _("Invoice item does not exist")
                },
            )

        return Response(
            data={
                "ok": True,
                "invoice_item": invoice_item,
            },
            status=status.HTTP_200_OK,
        )