from django.test import LiveServerTestCase
from django.urls import reverse
from rest_framework.test import RequestsClient

from src.apps.authentication.services import login_user_by_id
from src.utils.fakers import UserFactory
from src.utils.fakers.buyer import BuyerFactory


class TestGetBuyer(LiveServerTestCase):

    def setUp(self):
        self.rc = RequestsClient()

        self.user = UserFactory()
        self.access_token = login_user_by_id(
            self.user.id
        ).get("access_token")

        self.buyer = BuyerFactory()

    def make_request(self, buyer_id, headers=None):
        url = self.live_server_url + reverse(
            "buyer",
            kwargs={"id": buyer_id},
        )

        return self.rc.get(
            url,
            headers=headers,
        )

    def test_unauthorized(self):
        response = self.make_request(
            buyer_id=self.buyer.id
        )

        self.assertEqual(
            response.status_code,
            401,
        )

    def test_get_nonexistent_buyer(self):
        invalid_id = "00000000-0000-0000-0000-000000000000"

        response = self.make_request(
            buyer_id=invalid_id,
            headers={"access": self.access_token},
        )

        self.assertEqual(
            response.status_code,
            404,
        )

    def test_valid_get_buyer(self):
        response = self.make_request(
            buyer_id=self.buyer.id,
            headers={"access": self.access_token},
        )

        self.assertEqual(
            response.status_code,
            200,
        )

        data = response.json()

        self.assertTrue(
            data.get("ok")
        )

        self.assertIn(
            "buyer",
            data,
        )