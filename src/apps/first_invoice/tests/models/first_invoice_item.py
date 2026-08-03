from decimal import Decimal
from django.test import TestCase
from src.utils.fakers.first_invoice import FirstInvoiceItemFactory, FirstInvoiceFactory



class Test_First_Invoice_Item(TestCase):
    
    def setUp(self):
        self.our_invoice = FirstInvoiceFactory()
        
    def test_model_first_invoice_item(self):
        item = FirstInvoiceItemFactory(invoice=self.our_invoice)
        
        self.assertIsNotNone(item.id)
        self.assertEqual(item.invoice, self.our_invoice)
        self.assertIsNotNone(item.description)
        self.assertGreater(item.quantity, 0)
        self.assertGreater(item.unit_price, 0)
        self.assertEqual(item.total_price, item.quantity * item.unit_price)
        
    def test_item_total_price_calculation(self):
        item = FirstInvoiceItemFactory(
            invoice=self.our_invoice,
            quantity=Decimal("5.00"),
            unit_price=Decimal("10000.00"),
        )
        
        self.assertEqual(item.total_price, Decimal("50000.00"))