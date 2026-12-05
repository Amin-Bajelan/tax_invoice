from django.utils.translation import gettext_lazy as _
from rest_framework import status
from src.api.views.permissions import IsCompanyOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.company.services import delete_company
from src.static import ErrorEnum
from src.utils.exceptions import NotFoundException


class DeleteCompanyAPIView(APIView):
    permission_classes = [IsCompanyOwner]

    def delete(self, request, *args, **kwargs):
        company_id = kwargs.get("id")


        deleted = delete_company(
            company_id,
        )

        if not deleted:
            raise NotFoundException(
                error_type=[ErrorEnum.Company.COMPANY_NOT_FOUND],
                message={"error": _("Company does not exist")},
            )

        return Response(
            data={
                "deleted": deleted,
                "status": status.HTTP_200_OK,
            },
            status=status.HTTP_200_OK,
        )