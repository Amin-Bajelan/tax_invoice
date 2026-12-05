from django.utils.translation import gettext_lazy as _
from rest_framework import status
from src.api.views.permissions import IsFirstInvoiceOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.first_invoice.services.get_first_invoice import (
    get_first_invoice_by_id_service,
)
from src.static import ErrorEnum
from src.utils.exceptions import NotFoundException


class GetFirstInvoiceAPIView(APIView):
    permission_classes = [IsFirstInvoiceOwner]

    def get(self, request, *args, **kwargs):
        invoice_id = kwargs.get("id")


        invoice = get_first_invoice_by_id_service(
            invoice_id
        )

        if not invoice:
            raise NotFoundException(
                error_type=[
                    ErrorEnum.FirstInvoice.FIRST_INVOICE_NOT_FOUND
                ],
                message={
                    "error": _("First invoice does not exist")
                },
            )

        return Response(
            data={
                "ok": True,
                "invoice": invoice,
            },
            status=status.HTTP_200_OK,
        )