from rest_framework import status
from src.api.views.permissions import IsFirstInvoiceOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.first_invoice.services import update_first_invoice


class UpdateFirstInvoiceAPIView(APIView):
    permission_classes = [IsFirstInvoiceOwner]

    def patch(self, request, *args, **kwargs):
        invoice_id = kwargs.get("id")


        data = request.data.copy()

        updated, invoice, errs = update_first_invoice(
            id=invoice_id,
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
                "data": invoice,
                "status": status.HTTP_200_OK,
            },
            status=status.HTTP_200_OK,
        )