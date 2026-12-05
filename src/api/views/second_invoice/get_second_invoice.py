from django.utils.translation import gettext_lazy as _
from rest_framework import status
from src.api.views.permissions import IsSecondInvoiceOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.second_invoice.services.get_second_invoice_service import (
    get_second_invoice_by_id_service
)
from src.static import ErrorEnum
from src.utils.exceptions import NotFoundException


class GetSecondInvoiceAPIView(APIView):
    permission_classes = [IsSecondInvoiceOwner]

    def get(self, request, *args, **kwargs):
        second_invoice_id = kwargs.get("id")


        second_invoice = get_second_invoice_by_id_service(
            second_invoice_id=second_invoice_id
        )

        if not second_invoice:
            raise NotFoundException(
                error_type=[
                    ErrorEnum.SecondInvoice.SECOND_INVOICE_NOT_FOUND
                ],
                message={
                    "error": _("Second invoice does not exist")
                },
            )

        return Response(
            data={
                "ok": True,
                "invoice": second_invoice,
            },
            status=status.HTTP_200_OK,
        )