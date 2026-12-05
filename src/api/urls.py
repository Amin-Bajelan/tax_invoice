from django.urls import include, path

from src.api.url_patterns_v0_0_0.website import website_urlpatterns
from src.api.url_patterns_v0_0_0.openapi import openapi_urlpatterns
from src.api.url_patterns_v0_0_0.authentication import authentication_urlpatterns
from src.api.url_patterns_v0_0_0.buyer import buyer_urlpatterns
from src.api.url_patterns_v0_0_0.company import company_urlpatterns
from src.api.url_patterns_v0_0_0.first_invoice import first_invoice_urlpatterns
from src.api.url_patterns_v0_0_0.second_invoice import second_invoice_urlpatterns
from src.api.url_patterns_v0_0_0.third_invoice import third_invoice_urlpatterns
from src.api.url_patterns_v0_0_0.invoice_item import invoice_item_urlpatterns
from settings import ENABLE_SWAGGER

V_0_0_0_url_patterns = [
    path("website/", include(website_urlpatterns)),
    path("auth/", include(authentication_urlpatterns)),
    path("buyer/", include(buyer_urlpatterns)),
    path("company/", include(company_urlpatterns)),
    path("first-invoice/", include(first_invoice_urlpatterns)),
    path("second-invoice/", include(second_invoice_urlpatterns)),
    path("third-invoice/", include(third_invoice_urlpatterns)),
    path("invoice-item/", include(invoice_item_urlpatterns)),
]

if ENABLE_SWAGGER:
    V_0_0_0_url_patterns += [
        path("openapi/", include(openapi_urlpatterns)),
    ]


urlpatterns = [
    path("V0.0.0/", include(V_0_0_0_url_patterns)),
]
