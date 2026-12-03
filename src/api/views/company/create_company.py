from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.company.services import create_company
from src.utils.exceptions import BadRequestException


class CreateCompanyAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        data = request.data.copy()

        data["owner"] = request.user.id

        created, company, errs = create_company(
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
                "data": company,
                "status": status.HTTP_201_CREATED,
            },
            status=status.HTTP_201_CREATED,
        )