from rest_framework import status
from src.api.views.permissions import IsInvoiceItemOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.invoice_item.services.get_invoice_item_service import (
    get_list_invoice_items_by_user_id_service,
)


class GetInvoiceItemListAPIView(APIView):
    permission_classes = [IsInvoiceItemOwner]

    def get(self, request, *args, **kwargs):
        user_id = request.user.id

        invoice_items = get_list_invoice_items_by_user_id_service(
            user_id=user_id
        )

        if invoice_items is None:
            invoice_items = []

        return Response(
            data={
                "ok": True,
                "invoice_items": invoice_items,
            },
            status=status.HTTP_200_OK,
        )