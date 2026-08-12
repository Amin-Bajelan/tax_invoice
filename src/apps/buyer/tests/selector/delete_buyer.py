# src/apps/buyer/tests/test_delete_buyer.py

from django.test import TestCase
from uuid import uuid4

from src.apps.buyer.models.models import Buyer
from src.apps.buyer.selector.delete_buyer import delete_buyer_by_id
from src.utils.fakers import BuyerFactory


class TestDeleteBuyer(TestCase):

    def test_delete_buyer_by_id_success(self):
        buyer = BuyerFactory()
        
        self.assertTrue(delete_buyer_by_id(buyer_id=buyer.id))
        self.assertFalse(Buyer.objects.filter(id=buyer.id).exists())

    def test_delete_buyer_by_id_with_string_uuid(self):
        buyer = BuyerFactory()
        
        self.assertTrue(delete_buyer_by_id(buyer_id=str(buyer.id)))
        self.assertFalse(Buyer.objects.filter(id=buyer.id).exists())

    def test_delete_buyer_by_id_not_found(self):
        self.assertFalse(delete_buyer_by_id(buyer_id=uuid4()))

    def test_delete_buyer_by_id_invalid_uuid(self):
        self.assertFalse(delete_buyer_by_id(buyer_id="invalid"))

    def test_delete_buyer_by_id_already_deleted(self):
        buyer = BuyerFactory()
        buyer.delete()
        
        self.assertFalse(delete_buyer_by_id(buyer_id=buyer.id))