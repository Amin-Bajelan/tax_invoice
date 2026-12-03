# src/apps/second_invoice/tests/test_create_second_invoice_service.py

from django.test import TestCase

from src.apps.second_invoice.models import SecondInvoice
from src.apps.second_invoice.services.create_second_invoice_service import create_second_invoice_service
from src.utils.fakers import CompanyFactory, BuyerFactory


class TestCreateSecondInvoiceService(TestCase):

    def test_create_second_invoice_service_success(self):
        seller = CompanyFactory()
        buyer = BuyerFactory()
        
        data = {
            "seller": str(seller.id),
            "buyer": str(buyer.id),
            "invoice_number": "INV-001",
            "issue_datetime": "2024-01-01T10:00:00Z",
            "payment_method": "cash",
            "tax_rate": "10.00",
            "tax_amount": "100.00",
            "total_amount": "1100.00",
            "digital_signature": "signature",
            "status": "draft",
        }
        
        created, invoice_data, errors = create_second_invoice_service(data=data)
        
        self.assertTrue(created)
        self.assertEqual(invoice_data['invoice_number'], "INV-001")
        self.assertEqual(invoice_data['total_amount'], "1100.00")
        self.assertEqual(errors, {})

    def test_create_second_invoice_service_missing_required_fields(self):
        data = {}
        
        created, invoice_data, errors = create_second_invoice_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('seller', errors['errors'])
        self.assertIn('invoice_number', errors['errors'])

    def test_create_second_invoice_service_duplicate_invoice_number(self):
        seller = CompanyFactory()
        buyer = BuyerFactory()
        
        SecondInvoiceFactory(invoice_number="INV-001")
        
        data = {
            "seller": str(seller.id),
            "buyer": str(buyer.id),
            "invoice_number": "INV-001",
            "issue_datetime": "2024-01-01T10:00:00Z",
            "payment_method": "cash",
            "tax_rate": "10.00",
            "tax_amount": "100.00",
            "total_amount": "1100.00",
            "digital_signature": "signature",
        }
        
        created, invoice_data, errors = create_second_invoice_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('invoice_number', errors['errors'])

    def test_create_second_invoice_service_invalid_seller(self):
        buyer = BuyerFactory()
        
        data = {
            "seller": "invalid-uuid",
            "buyer": str(buyer.id),
            "invoice_number": "INV-001",
            "issue_datetime": "2024-01-01T10:00:00Z",
            "payment_method": "cash",
            "tax_rate": "10.00",
            "tax_amount": "100.00",
            "total_amount": "1100.00",
            "digital_signature": "signature",
        }
        
        created, invoice_data, errors = create_second_invoice_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('seller', errors['errors'])

    def test_create_second_invoice_service_invalid_total_amount(self):
        seller = CompanyFactory()
        buyer = BuyerFactory()
        
        data = {
            "seller": str(seller.id),
            "buyer": str(buyer.id),
            "invoice_number": "INV-001",
            "issue_datetime": "2024-01-01T10:00:00Z",
            "payment_method": "cash",
            "tax_rate": "10.00",
            "tax_amount": "100.00",
            "total_amount": "-100.00",
            "digital_signature": "signature",
        }
        
        created, invoice_data, errors = create_second_invoice_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('total_amount', errors['errors'])