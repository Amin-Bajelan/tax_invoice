from django.utils.translation import gettext_lazy as _
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.company.services.get_company import get_company_by_id_service
from src.static import ErrorEnum
from src.utils.exceptions import NotFoundException


class GetCompanyAPIView(APIView):
    """
    Get specific company by id
    """

    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        company_id = kwargs.get("id")

        company = get_company_by_id_service(company_id)

        if not company:
            raise NotFoundException(
                error_type=[ErrorEnum.Company.COMPANY_NOT_FOUND],
                message={"error": _("Company does not exist")},
            )

        return Response(
            data={
                "ok": True,
                "company": company,
            },
            status=status.HTTP_200_OK,
        )