from rest_framework import status
from src.api.views.permissions import IsThirdInvoiceOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.third_invoice.services import (
    update_third_invoice_service
)


class UpdateThirdInvoiceAPIView(APIView):
    permission_classes = [IsThirdInvoiceOwner]

    def patch(self, request, *args, **kwargs):
        third_invoice_id = kwargs.get("id")


        data = request.data.copy()

        updated, third_invoice, errs = update_third_invoice_service(
            id=third_invoice_id,
            data=data,
        )

        if errs:
            return Response(
                data={
                    "updated": updated,
                    "message": errs,
                    "status": status.HTTP_400_BAD_REQUEST,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            data={
                "updated": updated,
                "data": third_invoice,
                "status": status.HTTP_200_OK,
            },
            status=status.HTTP_200_OK,
        )