from rest_framework import status
from src.api.views.permissions import IsCompanyOwner
from rest_framework.response import Response
from rest_framework.views import APIView

from src.apps.company.services.get_company import (
    get_list_companyby_user_id_service,
)


class GetCompanyListAPIView(APIView):
    """
    Get companies of authenticated user
    """

    permission_classes = [IsCompanyOwner]

    def get(self, request, *args, **kwargs):
        user_id = request.user.id

        companies = get_list_companyby_user_id_service(
            user_id=user_id
        )

        if companies is None:
            companies = []

        return Response(
            data={
                "ok": True,
                "companies": companies,
            },
            status=status.HTTP_200_OK,
        )