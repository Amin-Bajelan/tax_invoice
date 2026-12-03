from django.urls import path

from src.api.views.buyer import (
    BuyerAPIView,
    CreateBuyerAPIView,
    GetBuyerListAPIView,
)

buyer_urlpatterns = [
    path(
        "",
        GetBuyerListAPIView.as_view(),
        name="buyer-list",
    ),
    path(
        "create/",
        CreateBuyerAPIView.as_view(),
        name="create_buyer",
    ),
    path(
        "<uuid:id>/",
        BuyerAPIView.as_view(),
        name="buyer",
    ),
]