from rest_framework import status
from src.api.views.permissions import IsInvoiceItemOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.invoice_item.services import update_invoice_item_service


class UpdateInvoiceItemAPIView(APIView):
    permission_classes = [IsInvoiceItemOwner]

    def patch(self, request, *args, **kwargs):
        invoice_item_id = kwargs.get("id")


        data = request.data.copy()

        updated, invoice_item, errs = update_invoice_item_service(
            item_id=invoice_item_id,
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
                "data": invoice_item,
                "status": status.HTTP_200_OK,
            },
            status=status.HTTP_200_OK,
        )