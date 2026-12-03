from django.utils.translation import gettext_lazy as _
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from src.apps.buyer.services.get_buyer import get_buyer_by_id_service
from src.utils.exceptions import NotFoundException
from src.static import ErrorEnum


class GetBuyerAPIView(APIView):
    """
    Get specific buyer by id
    """

    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        buyer_id = kwargs.get("id")

        buyer = get_buyer_by_id_service(buyer_id)

        if not buyer:
            raise NotFoundException(
                error_type=[ErrorEnum.Buyer.BUYER_NOT_FOUND],
                message={"error": _("Buyer does not exist")},
            )

        return Response(
            data={
                "ok": True,
                "buyer": buyer,
            },
            status=status.HTTP_200_OK,
        )