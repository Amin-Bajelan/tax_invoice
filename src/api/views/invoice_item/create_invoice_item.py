from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.invoice_item.services.create_invoice_item_service import create_invoice_item
from src.utils.exceptions import BadRequestException


class CreateInvoiceItemAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        data = request.data.copy()

        created, invoice_item, errs = create_invoice_item(
            data=data,
        )

        if errs:
            raise BadRequestException(
                message=errs.get("errors"),
                error_type=errs.get("error_type"),
            )

        return Response(
            data={
                "created": created,
                "data": invoice_item,
                "status": status.HTTP_201_CREATED,
            },
            status=status.HTTP_201_CREATED,
        )