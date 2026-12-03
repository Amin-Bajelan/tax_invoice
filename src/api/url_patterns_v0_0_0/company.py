from django.urls import path

from src.api.views.company import (
    CompanyAPIView,
    CreateCompanyAPIView,
    GetCompanyListAPIView,
)

company_urlpatterns = [
    path(
        "",
        GetCompanyListAPIView.as_view(),
        name="company-list",
    ),
    path(
        "create/",
        CreateCompanyAPIView.as_view(),
        name="create_company",
    ),
    path(
        "<uuid:id>/",
        CompanyAPIView.as_view(),
        name="company",
    ),
]