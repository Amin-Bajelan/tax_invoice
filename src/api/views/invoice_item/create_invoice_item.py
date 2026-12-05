from rest_framework import status
from src.api.views.permissions import IsInvoiceItemOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.invoice_item.services.create_invoice_item_service import create_invoice_item_service
from src.utils.exceptions import BadRequestException


class CreateInvoiceItemAPIView(APIView):
    permission_classes = [IsInvoiceItemOwner]

    def post(self, request, *args, **kwargs):
        data = request.data.copy()


        created, invoice_item, errs = create_invoice_item_service(
            data=data,
        )

        if errs:
            raise BadRequestException(
                message=errs.get("errors"),
                error_type=errs.get("error_types"),
            )

        return Response(
            data={
                "created": created,
                "data": invoice_item,
                "status": status.HTTP_201_CREATED,
            },
            status=status.HTTP_201_CREATED,
        )