from rest_framework import status
from src.api.views.permissions import IsFirstInvoiceOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.first_invoice.services import create_first_invoice_service
from src.utils.exceptions import BadRequestException


class CreateFirstInvoiceAPIView(APIView):
    permission_classes = [IsFirstInvoiceOwner]

    def post(self, request, *args, **kwargs):
        data = request.data.copy()


        created, invoice, errs = create_first_invoice_service(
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
                "data": invoice,
                "status": status.HTTP_201_CREATED,
            },
            status=status.HTTP_201_CREATED,
        )