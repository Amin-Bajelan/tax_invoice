from django.utils import timezone
from src.api.tests.views.api_test_case import AuthenticatedAPITestCase
from src.utils.fakers.first_invoice import FirstInvoiceFactory
from src.utils.fakers.company import CompanyFactory
from src.utils.fakers.buyer import BuyerFactory


class TestFirstInvoiceAPI(AuthenticatedAPITestCase):
    endpoint_name = 'first-invoice'

    def setUp(self):
        super().setUp()
        self.company = CompanyFactory(owner=self.user)
        self.buyer = BuyerFactory(company=self.company)
        self.obj = FirstInvoiceFactory(seller=self.company, buyer=self.buyer)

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
        response = self.make_request("get", endpoint_name='first-invoice-list', headers=self.auth_headers)
        self.assertEqual(response.status_code, 200, response.text)
        data = response.json()
        self.assertTrue(data.get("ok"))
        self.assertIsInstance(data.get('invoices'), list)

    def test_create_object(self):
        payload = {
            "seller": str(self.company.id),
            "buyer": str(self.buyer.id),
            "invoice_number": "FIRST-API-CREATE-0001",
            "issue_datetime": timezone.now().isoformat(),
            "payment_method": "cash",
            "cash_amount": "100.00",
            "credit_amount": "0.00",
            "tax_rate": "9.00",
            "tax_amount": "9.00",
            "toll_amount": "0.00",
            "total_amount": "109.00",
            "digital_signature": "test-signature",
            "status": "draft"
        }
        response = self.make_request("post", endpoint_name='create_first_invoice', data=payload, headers=self.auth_headers)
        self.assertEqual(response.status_code, 201, response.text)
        self.assertTrue(response.json().get("created"))

    def test_update_object(self):
        response = self.make_request("patch", object_id=self.obj.id, data={'invoice_number': 'FIRST-API-UPDATED'}, headers=self.auth_headers)
        self.assertEqual(response.status_code, 200, response.text)
        self.assertTrue(response.json().get("updated"))

    def test_delete_object(self):
        response = self.make_request("delete", object_id=self.obj.id, headers=self.auth_headers)
        self.assertEqual(response.status_code, 200, response.text)
        self.assertTrue(response.json().get("deleted"))
