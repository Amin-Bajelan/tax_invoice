from django.utils.translation import gettext_lazy as _
from rest_framework import status
from src.api.views.permissions import IsThirdInvoiceOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.third_invoice.services import (
    delete_third_invoice_service
)
from src.static import ErrorEnum
from src.utils.exceptions import NotFoundException


class DeleteThirdInvoiceAPIView(APIView):
    permission_classes = [IsThirdInvoiceOwner]

    def delete(self, request, *args, **kwargs):
        third_invoice_id = kwargs.get("id")


        deleted = delete_third_invoice_service(
            third_invoice_id,
        )

        if not deleted:
            raise NotFoundException(
                error_type=[
                    ErrorEnum.ThirdInvoice.THIRD_INVOICE_NOT_FOUND
                ],
                message={
                    "error": _("Third invoice does not exist")
                },
            )

        return Response(
            data={
                "deleted": deleted,
                "status": status.HTTP_200_OK,
            },
            status=status.HTTP_200_OK,
        )