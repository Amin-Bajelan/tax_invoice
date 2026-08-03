from decimal import Decimal
from django.test import TestCase
from src.utils.fakers.first_invoice import FirstInvoiceFactory, FirstInvoiceItemFactory
from src.utils.fakers.company import CompanyFactory
from src.utils.fakers.buyer import BuyerFactory


class Test_First_Invoice(TestCase):
    
    def setUp(self):
        self.our_company = CompanyFactory()
        self.our_buyer = BuyerFactory()
        
    def test_model_first_invoice(self):
        invoice = FirstInvoiceFactory(
            seller=self.our_company,
            buyer=self.our_buyer,
        )
        
        self.assertIsNotNone(invoice.id)
        self.assertEqual(invoice.seller, self.our_company)
        self.assertEqual(invoice.buyer, self.our_buyer)
        self.assertIsNotNone(invoice.invoice_number)
        self.assertIsNotNone(invoice.total_amount)
        self.assertGreater(invoice.total_amount, 0)
        
    def test_invoice_with_specific_status(self):
        invoice = FirstInvoiceFactory(
            seller=self.our_company,
            buyer=self.our_buyer,
            status='sent'
        )
        
        self.assertEqual(invoice.status, 'sent')
        
    def test_invoice_with_cash_payment(self):
        invoice = FirstInvoiceFactory(
            seller=self.our_company,
            buyer=self.our_buyer,
            payment_method='cash',
            cash_amount=Decimal("1000000.00"),
            credit_amount=Decimal("0.00"),
        )
        
        self.assertEqual(invoice.payment_method, 'cash')
        self.assertEqual(invoice.credit_amount, Decimal("0.00"))
    
    def test_invoice_with_items(self):
        invoice = FirstInvoiceFactory(
            seller=self.our_company,
            buyer=self.our_buyer,
        )

        item = FirstInvoiceItemFactory(invoice=invoice)
        
        self.assertEqual(item.invoice, invoice)
        self.assertEqual(item.total_price, item.quantity * item.unit_price)
        self.assertGreater(item.total_price, 0)