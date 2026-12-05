from rest_framework import status
from src.api.views.permissions import IsThirdInvoiceOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.third_invoice.services import (
    create_third_invoice_service
)
from src.utils.exceptions import BadRequestException


class CreateThirdInvoiceAPIView(APIView):
    permission_classes = [IsThirdInvoiceOwner]

    def post(self, request, *args, **kwargs):
        data = request.data.copy()


        created, third_invoice, errs = create_third_invoice_service(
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
                "data": third_invoice,
                "status": status.HTTP_201_CREATED,
            },
            status=status.HTTP_201_CREATED,
        )