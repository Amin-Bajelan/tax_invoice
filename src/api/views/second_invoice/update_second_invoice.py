from rest_framework import status
from src.api.views.permissions import IsSecondInvoiceOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.second_invoice.services.update_second_invoice_service import (
    update_second_invoice_service
)


class UpdateSecondInvoiceAPIView(APIView):
    permission_classes = [IsSecondInvoiceOwner]

    def patch(self, request, *args, **kwargs):
        second_invoice_id = kwargs.get("id")


        data = request.data.copy()

        updated, second_invoice, errs = update_second_invoice_service(
            id=second_invoice_id,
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
                "data": second_invoice,
                "status": status.HTTP_200_OK,
            },
            status=status.HTTP_200_OK,
        )