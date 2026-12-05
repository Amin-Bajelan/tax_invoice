from django.utils import timezone
from src.api.tests.views.api_test_case import AuthenticatedAPITestCase
from src.utils.fakers.company import CompanyFactory


class TestCompanyAPI(AuthenticatedAPITestCase):
    endpoint_name = 'company'

    def setUp(self):
        super().setUp()
        self.obj = CompanyFactory(owner=self.user)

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
        self.assertIn('company', data)

    def test_get_list(self):
        response = self.make_request("get", endpoint_name='company-list', headers=self.auth_headers)
        self.assertEqual(response.status_code, 200, response.text)
        data = response.json()
        self.assertTrue(data.get("ok"))
        self.assertIsInstance(data.get('companies'), list)

    def test_create_object(self):
        payload = {
            "company_name": "API Test Company",
            "national_id": "98765432101",
            "economic_code": "987654321012",
            "address": "Test address",
            "phone": "02112345678",
            "postal_code": "1234567890"
        }
        response = self.make_request("post", endpoint_name='create_company', data=payload, headers=self.auth_headers)
        self.assertEqual(response.status_code, 201, response.text)
        self.assertTrue(response.json().get("created"))

    def test_update_object(self):
        response = self.make_request("patch", object_id=self.obj.id, data={'company_name': 'Updated Company'}, headers=self.auth_headers)
        self.assertEqual(response.status_code, 200, response.text)
        self.assertTrue(response.json().get("updated"))

    def test_delete_object(self):
        response = self.make_request("delete", object_id=self.obj.id, headers=self.auth_headers)
        self.assertEqual(response.status_code, 200, response.text)
        self.assertTrue(response.json().get("deleted"))
