from django.utils.translation import gettext_lazy as _
from rest_framework import status
from src.api.views.permissions import IsSecondInvoiceOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.second_invoice.services.delete_second_invoice_service import(
    delete_second_invoice_service
) 
from src.static import ErrorEnum
from src.utils.exceptions import NotFoundException


class DeleteSecondInvoiceAPIView(APIView):
    permission_classes = [IsSecondInvoiceOwner]

    def delete(self, request, *args, **kwargs):
        second_invoice_id = kwargs.get("id")


        deleted = delete_second_invoice_service(
            second_invoice_id,
        )

        if not deleted:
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
                "deleted": deleted,
                "status": status.HTTP_200_OK,
            },
            status=status.HTTP_200_OK,
        )