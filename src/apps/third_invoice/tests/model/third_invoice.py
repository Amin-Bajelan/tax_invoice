from src.apps.third_invoice.models.models import ThirdInvoice
from django.test import TestCase
from django.utils import timezone
from decimal import Decimal
from src.utils.fakers.company import CompanyFactory


class TestModelThirdInvoice(TestCase):
    def setUp(self):
        self.company = CompanyFactory()
        
        self.invoice = ThirdInvoice.objects.create(
            seller=self.company,
            terminal_number="TERM-001",
            invoice_number="INV-001",
            transaction_datetime=timezone.now(),
            tracking_code="TRACK-001",
            total_amount=Decimal("1500.00"),
            buyer_card_last_four="1234",
            digital_signature="signature_123",
            status="draft"
        )

    def test_create_invoice_success(self):
        self.assertEqual(self.invoice.seller, self.company)
        self.assertEqual(self.invoice.terminal_number, "TERM-001")
        self.assertEqual(self.invoice.invoice_number, "INV-001")
        self.assertEqual(self.invoice.total_amount, Decimal("1500.00"))
        self.assertEqual(self.invoice.status, "draft")
        self.assertTrue(self.invoice.is_active)
        self.assertIsNotNone(self.invoice.id)

    def test_invoice_str_method(self):
        self.assertEqual(str(self.invoice), "INV-001")

    def test_unique_invoice_number(self):
        with self.assertRaises(Exception):
            ThirdInvoice.objects.create(
                seller=self.company,
                terminal_number="TERM-002",
                invoice_number="INV-001",  
                transaction_datetime=timezone.now(),
                tracking_code="TRACK-002",
                total_amount=Decimal("2000.00"),
                buyer_card_last_four="5678",
                digital_signature="signature_456",
                status="draft"
            )

    def test_unique_tracking_code(self):
        with self.assertRaises(Exception):
            ThirdInvoice.objects.create(
                seller=self.company,
                terminal_number="TERM-003",
                invoice_number="INV-003",
                transaction_datetime=timezone.now(),
                tracking_code="TRACK-001",
                total_amount=Decimal("2000.00"),
                buyer_card_last_four="5678",
                digital_signature="signature_456",
                status="draft"
            )