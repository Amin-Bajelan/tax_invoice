from django.test import LiveServerTestCase
from django.urls import reverse
from rest_framework.test import RequestsClient

from src.apps.authentication.services import login_user_by_id
from src.utils.fakers import UserFactory


class AuthenticatedAPITestCase(LiveServerTestCase):
    endpoint_name = None

    def setUp(self):
        super().setUp()
        self.rc = RequestsClient()
        self.user = UserFactory()
        self.access_token = login_user_by_id(self.user.id).get("access_token")
        self.auth_headers = {"access": self.access_token}

    def make_request(self, method, endpoint_name=None, object_id=None,
                     data=None, headers=None):
        endpoint_name = endpoint_name or self.endpoint_name
        kwargs = {"id": object_id} if object_id is not None else {}
        url = self.live_server_url + reverse(endpoint_name, kwargs=kwargs)
        request_headers = headers
        if method.lower() in ("post", "patch", "put"):
            return getattr(self.rc, method.lower())(
                url, json=data or {}, headers=request_headers
            )
        return getattr(self.rc, method.lower())(url, headers=request_headers)
