from rest_framework import status
from src.api.views.permissions import IsSecondInvoiceOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.second_invoice.services.create_second_invoice_service import(
    create_second_invoice_service
)
from src.utils.exceptions import BadRequestException


class CreateSecondInvoiceAPIView(APIView):
    permission_classes = [IsSecondInvoiceOwner]

    def post(self, request, *args, **kwargs):
        data = request.data.copy()


        created, second_invoice, errs = create_second_invoice_service(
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
                "data": second_invoice,
                "status": status.HTTP_201_CREATED,
            },
            status=status.HTTP_201_CREATED,
        )