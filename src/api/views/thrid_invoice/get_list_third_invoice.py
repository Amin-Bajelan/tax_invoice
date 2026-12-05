from rest_framework import status
from src.api.views.permissions import IsThirdInvoiceOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.third_invoice.services import (
    get_list_third_invoice_by_user_id_service,
)


class GetThirdInvoiceListAPIView(APIView):
    permission_classes = [IsThirdInvoiceOwner]

    def get(self, request, *args, **kwargs):
        user_id = request.user.id

        third_invoices = get_list_third_invoice_by_user_id_service(
            user_id=user_id
        )

        if third_invoices is None:
            third_invoices = []

        return Response(
            data={
                "ok": True,
                "invoices": third_invoices,
            },
            status=status.HTTP_200_OK,
        )