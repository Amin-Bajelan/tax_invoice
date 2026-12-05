from django.utils.translation import gettext_lazy as _
from rest_framework import status
from src.api.views.permissions import IsThirdInvoiceOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.third_invoice.services import (
    get_third_invoice_by_id_service,
)
from src.static import ErrorEnum
from src.utils.exceptions import NotFoundException


class GetThirdInvoiceAPIView(APIView):
    permission_classes = [IsThirdInvoiceOwner]

    def get(self, request, *args, **kwargs):
        third_invoice_id = kwargs.get("id")


        third_invoice = get_third_invoice_by_id_service(
            third_invoice_id=third_invoice_id
        )

        if not third_invoice:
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
                "ok": True,
                "invoice": third_invoice,
            },
            status=status.HTTP_200_OK,
        )