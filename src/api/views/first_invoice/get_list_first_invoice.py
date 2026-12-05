from rest_framework import status
from src.api.views.permissions import IsFirstInvoiceOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.first_invoice.services.get_first_invoice import (
    get_list_first_invoice_by_user_id_service,
)


class GetFirstInvoiceListAPIView(APIView):
    permission_classes = [IsFirstInvoiceOwner]

    def get(self, request, *args, **kwargs):
        user_id = request.user.id

        invoices = get_list_first_invoice_by_user_id_service(
            user_id=user_id
        )

        if invoices is None:
            invoices = []

        return Response(
            data={
                "ok": True,
                "invoices": invoices,
            },
            status=status.HTTP_200_OK,
        )