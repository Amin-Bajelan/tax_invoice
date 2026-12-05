from django.utils.translation import gettext_lazy as _
from rest_framework import status
from src.api.views.permissions import IsInvoiceItemOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.invoice_item.services.delete_invoice_item_service import delete_invoice_item_service
from src.static import ErrorEnum
from src.utils.exceptions import NotFoundException


class DeleteInvoiceItemAPIView(APIView):
    permission_classes = [IsInvoiceItemOwner]

    def delete(self, request, *args, **kwargs):
        invoice_item_id = kwargs.get("id")


        deleted = delete_invoice_item_service(
            invoice_item_id,
        )

        if not deleted:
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
                "deleted": deleted,
                "status": status.HTTP_200_OK,
            },
            status=status.HTTP_200_OK,
        )