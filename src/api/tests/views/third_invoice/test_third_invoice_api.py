from django.utils import timezone
from src.api.tests.views.api_test_case import AuthenticatedAPITestCase
from src.utils.fakers.third_invoice import ThirdInvoiceFactory
from src.utils.fakers.company import CompanyFactory


class TestThirdInvoiceAPI(AuthenticatedAPITestCase):
    endpoint_name = 'third-invoice'

    def setUp(self):
        super().setUp()
        self.company = CompanyFactory(owner=self.user)
        self.obj = ThirdInvoiceFactory(seller=self.company)

    def test_unauthorized(self):
        response = self.make_request("get", object_id=self.obj.id)
        self.assertEqual(response.status_code, 401)

    def test_get_nonexistent_object(self):
        response = self.make_request("get", object_id="00000000-0000-0000-0000-000000000000", headers=self.auth_headers)
        self.assertEqual(response.status_code, 404)

    def test_get_valid_object(self):
        response = self.make_request("get", object_id=self.obj.id, headers=self.auth_headers)
        self.assertEqual(response.status_code, 200, response.text)
        data = response.json()
        self.assertTrue(data.get("ok"))
        self.assertIn('invoice', data)

    def test_get_list(self):
        response = self.make_request("get", endpoint_name='third-invoice-list', headers=self.auth_headers)
        self.assertEqual(response.status_code, 200, response.text)
        data = response.json()
        self.assertTrue(data.get("ok"))
        self.assertIsInstance(data.get('invoices'), list)

    def test_create_object(self):
        payload = {
            "seller": str(self.company.id),
            "terminal_number": "TERM-API-0001",
            "invoice_number": "THIRD-API-CREATE-0001",
            "transaction_datetime": timezone.now().isoformat(),
            "tracking_code": "TRACK-API-0001",
            "total_amount": "109.00",
            "buyer_card_last_four": "1234",
            "digital_signature": "test-signature",
            "status": "draft"
        }
        response = self.make_request("post", endpoint_name='create_third_invoice', data=payload, headers=self.auth_headers)
        self.assertEqual(response.status_code, 201, response.text)
        self.assertTrue(response.json().get("created"))

    def test_update_object(self):
        response = self.make_request("patch", object_id=self.obj.id, data={'terminal_number': 'TERM-UPDATED'}, headers=self.auth_headers)
        self.assertEqual(response.status_code, 200, response.text)
        self.assertTrue(response.json().get("updated"))

    def test_delete_object(self):
        response = self.make_request("delete", object_id=self.obj.id, headers=self.auth_headers)
        self.assertEqual(response.status_code, 200, response.text)
        self.assertTrue(response.json().get("deleted"))
