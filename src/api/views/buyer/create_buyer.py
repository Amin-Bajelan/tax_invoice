from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.buyer.services.create_buyer import create_buyer
from src.utils.exceptions import BadRequestException


class CreateBuyerAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, *args, **kwargs):
        data = self.request.data

        created, buyer, errs = create_buyer(
            data=data,
        )

        if errs:
            raise BadRequestException(
                message=errs.get("errors"),
                error_type=errs.get("error_type"),
            )

        return Response(
            data={
                "created": created,
                "data": buyer,
                "status": status.HTTP_201_CREATED,
            },
            status=status.HTTP_201_CREATED,
        )