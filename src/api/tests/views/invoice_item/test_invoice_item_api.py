from django.utils import timezone
from src.api.tests.views.api_test_case import AuthenticatedAPITestCase
from src.utils.fakers.invoice_item import InvoiceItemFactory
from src.utils.fakers.company import CompanyFactory
from src.utils.fakers.buyer import BuyerFactory
from src.utils.fakers.first_invoice import FirstInvoiceFactory


class TestInvoiceItemAPI(AuthenticatedAPITestCase):
    endpoint_name = 'invoice-item'

    def setUp(self):
        super().setUp()
        self.company = CompanyFactory(owner=self.user)
        self.buyer = BuyerFactory(company=self.company)
        self.invoice = FirstInvoiceFactory(seller=self.company, buyer=self.buyer)
        self.obj = InvoiceItemFactory(first_invoice=self.invoice)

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
        self.assertIn('invoice_item', data)

    def test_get_list(self):
        response = self.make_request("get", endpoint_name='invoice-item-list', headers=self.auth_headers)
        self.assertEqual(response.status_code, 200, response.text)
        data = response.json()
        self.assertTrue(data.get("ok"))
        self.assertIsInstance(data.get('invoice_items'), list)

    def test_create_object(self):
        payload = {
            "first_invoice": str(self.invoice.id),
            "description": "API created item",
            "quantity": "2.00",
            "unit": "pc",
            "unit_price": "10.00",
            "total_price": "20.00"
        }
        response = self.make_request("post", endpoint_name='create_invoice_item', data=payload, headers=self.auth_headers)
        self.assertEqual(response.status_code, 201, response.text)
        self.assertTrue(response.json().get("created"))

    def test_update_object(self):
        response = self.make_request("patch", object_id=self.obj.id, data={'description': 'Updated invoice item'}, headers=self.auth_headers)
        self.assertEqual(response.status_code, 200, response.text)
        self.assertTrue(response.json().get("updated"))

    def test_delete_object(self):
        response = self.make_request("delete", object_id=self.obj.id, headers=self.auth_headers)
        self.assertEqual(response.status_code, 200, response.text)
        self.assertTrue(response.json().get("deleted"))
