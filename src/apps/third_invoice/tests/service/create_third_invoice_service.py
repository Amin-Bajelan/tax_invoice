# src/apps/third_invoice/tests/test_create_third_invoice_service.py

from django.test import TestCase

from src.apps.third_invoice.models import ThirdInvoice
from src.apps.third_invoice.services.create_third_invoice_service import create_third_invoice_service
from src.utils.fakers import CompanyFactory, ThirdInvoiceFactory


class TestCreateThirdInvoiceService(TestCase):

    def test_create_third_invoice_service_success(self):
        seller = CompanyFactory()
        
        data = {
            "seller": str(seller.id),
            "terminal_number": "TERM-001",
            "invoice_number": "INV-001",
            "transaction_datetime": "2024-01-01T10:00:00Z",
            "tracking_code": "TRACK-001",
            "total_amount": "1000.00",
            "buyer_card_last_four": "1234",
            "digital_signature": "signature",
            "status": "draft",
        }
        
        created, invoice_data, errors = create_third_invoice_service(data=data)
        
        self.assertTrue(created)
        self.assertEqual(invoice_data['invoice_number'], "INV-001")
        self.assertEqual(invoice_data['total_amount'], "1000.00")
        self.assertEqual(invoice_data['tracking_code'], "TRACK-001")
        self.assertEqual(errors, {})

    def test_create_third_invoice_service_missing_required_fields(self):
        data = {}
        
        created, invoice_data, errors = create_third_invoice_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('seller', errors['errors'])
        self.assertIn('invoice_number', errors['errors'])
        self.assertIn('tracking_code', errors['errors'])

    def test_create_third_invoice_service_duplicate_invoice_number(self):
        seller = CompanyFactory()
        
        ThirdInvoiceFactory(invoice_number="INV-001")
        
        data = {
            "seller": str(seller.id),
            "terminal_number": "TERM-001",
            "invoice_number": "INV-001",
            "transaction_datetime": "2024-01-01T10:00:00Z",
            "tracking_code": "TRACK-002",
            "total_amount": "1000.00",
            "buyer_card_last_four": "1234",
            "digital_signature": "signature",
        }
        
        created, invoice_data, errors = create_third_invoice_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('invoice_number', errors['errors'])

    def test_create_third_invoice_service_duplicate_tracking_code(self):
        seller = CompanyFactory()
        
        ThirdInvoiceFactory(tracking_code="TRACK-001")
        
        data = {
            "seller": str(seller.id),
            "terminal_number": "TERM-001",
            "invoice_number": "INV-002",
            "transaction_datetime": "2024-01-01T10:00:00Z",
            "tracking_code": "TRACK-001",
            "total_amount": "1000.00",
            "buyer_card_last_four": "1234",
            "digital_signature": "signature",
        }
        
        created, invoice_data, errors = create_third_invoice_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('tracking_code', errors['errors'])

    def test_create_third_invoice_service_invalid_seller(self):
        data = {
            "seller": "invalid-uuid",
            "terminal_number": "TERM-001",
            "invoice_number": "INV-001",
            "transaction_datetime": "2024-01-01T10:00:00Z",
            "tracking_code": "TRACK-001",
            "total_amount": "1000.00",
            "buyer_card_last_four": "1234",
            "digital_signature": "signature",
        }
        
        created, invoice_data, errors = create_third_invoice_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('seller', errors['errors'])

    def test_create_third_invoice_service_invalid_card_last_four(self):
        seller = CompanyFactory()
        
        data = {
            "seller": str(seller.id),
            "terminal_number": "TERM-001",
            "invoice_number": "INV-001",
            "transaction_datetime": "2024-01-01T10:00:00Z",
            "tracking_code": "TRACK-001",
            "total_amount": "1000.00",
            "buyer_card_last_four": "123",  # 3 digits instead of 4
            "digital_signature": "signature",
        }
        
        created, invoice_data, errors = create_third_invoice_service(data=data)
        
        self.assertFalse(created)
        self.assertIn('buyer_card_last_four', errors['errors'])