from rest_framework import status
from src.api.views.permissions import IsCompanyOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.company.services import create_company_service
from src.utils.exceptions import BadRequestException


class CreateCompanyAPIView(APIView):
    permission_classes = [IsCompanyOwner]

    def post(self, request, *args, **kwargs):
        data = request.data.copy()

        data["owner"] = request.user.id

        created, company, errs = create_company_service(
            data=data,
        )

        if errs:
            raise BadRequestException(
                message=errs.get("errors"),
                error_type=errs.get("error_types"),
            )

        return Response(
            data={
                "created": created,
                "data": company,
                "status": status.HTTP_201_CREATED,
            },
            status=status.HTTP_201_CREATED,
        )