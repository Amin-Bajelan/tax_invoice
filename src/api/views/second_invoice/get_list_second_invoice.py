from rest_framework import status
from src.api.views.permissions import IsSecondInvoiceOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.second_invoice.services.get_second_invoice_service import (
    get_list_second_invoice_by_user_id_service,
)


class GetSecondInvoiceListAPIView(APIView):
    permission_classes = [IsSecondInvoiceOwner]

    def get(self, request, *args, **kwargs):
        user_id = request.user.id

        second_invoices = get_list_second_invoice_by_user_id_service(
            user_id=user_id
        )

        if second_invoices is None:
            second_invoices = []

        return Response(
            data={
                "ok": True,
                "invoices": second_invoices,
            },
            status=status.HTTP_200_OK,
        )