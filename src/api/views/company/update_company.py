from rest_framework import status
from src.api.views.permissions import IsCompanyOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.company.services import update_company


class UpdateCompanyAPIView(APIView):
    permission_classes = [IsCompanyOwner]

    def patch(self, request, *args, **kwargs):
        company_id = kwargs.get("id")


        data = request.data.copy()

        updated, company, errs = update_company(
            id=company_id,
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
                "data": company,
                "status": status.HTTP_200_OK,
            },
            status=status.HTTP_200_OK,
        )