from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.buyer.services import update_buyer


class UpdateBuyerAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, *args, **kwargs):
        buyer_id = kwargs.get("id")

        data = request.data.copy()

        updated, buyer, errs = update_buyer(
            id=buyer_id,
            data=data,
        )

        if errs:
            return Response(
                data={
                    "updated": updated,
                    "message": errs,
                    "status": status.HTTP_400_BAD_REQUEST,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            data={
                "updated": updated,
                "data": buyer,
                "status": status.HTTP_200_OK,
            },
            status=status.HTTP_200_OK,
        )