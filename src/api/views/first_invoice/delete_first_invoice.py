from django.utils.translation import gettext_lazy as _
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.first_invoice.services import delete_first_invoice
from src.static import ErrorEnum
from src.utils.exceptions import NotFoundException


class DeleteFirstInvoiceAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, *args, **kwargs):
        invoice_id = kwargs.get("id")

        deleted = delete_first_invoice(
            invoice_id,
        )

        if not deleted:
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
                "deleted": deleted,
                "status": status.HTTP_200_OK,
            },
            status=status.HTTP_200_OK,
        )