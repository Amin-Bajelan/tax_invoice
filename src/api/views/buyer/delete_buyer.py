from django.utils.translation import gettext_lazy as _
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.buyer.services import delete_buyer
from src.utils.exceptions import NotFoundException
from src.static import ErrorEnum


class DeleteBuyerAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, *args, **kwargs):
        buyer_id = kwargs.get("id")

        deleted = delete_buyer(
            buyer_id,
        )

        if not deleted:
            raise NotFoundException(
                error_type=[ErrorEnum.Buyer.BUYER_NOT_FOUND],
                message={"error": _("buyer does not exist")},
            )

        return Response(
            data={
                "deleted": deleted,
                "status": status.HTTP_200_OK,
            },
            status=status.HTTP_200_OK,
        )