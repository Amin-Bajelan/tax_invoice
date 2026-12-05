from django.utils.translation import gettext_lazy as _
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from src.api.views.permissions import IsBuyerOwner

from src.apps.buyer.services.get_buyer import (
    get_list_buyers_by_company_id_service,
)
from src.utils.exceptions import NotFoundException
from src.static import ErrorEnum


class GetBuyerListAPIView(APIView):
    """
    Get list of buyers by company id
    """

    permission_classes = [IsBuyerOwner]

    def get(self, request, *args, **kwargs):
        company_id = request.query_params.get("company_id") or kwargs.get("company_id")

        buyers = get_list_buyers_by_company_id_service(company_id)

        if not buyers:
            raise NotFoundException(
                error_type=[ErrorEnum.Buyer.BUYER_NOT_FOUND],
                message={"error": _("No buyers found for this company")},
            )

        return Response(
            data={
                "ok": True,
                "buyers": buyers,
            },
            status=status.HTTP_200_OK,
        )