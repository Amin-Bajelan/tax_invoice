# src/apps/buyer/tests/test_delete_buyer_service.py

from django.test import TestCase
from uuid import uuid4

from src.apps.buyer.models import Buyer
from src.apps.buyer.services.delete_buyer import delete_buyer_by_id_service
from src.utils.fakers import BuyerFactory


class TestDeleteBuyerService(TestCase):

    def test_delete_buyer_by_id_service_success(self):
        buyer = BuyerFactory()
        
        self.assertTrue(delete_buyer_by_id_service(buyer_id=buyer.id))
        self.assertFalse(Buyer.objects.filter(id=buyer.id).exists())

    def test_delete_buyer_by_id_service_with_string_uuid(self):
        buyer = BuyerFactory()
        
        self.assertTrue(delete_buyer_by_id_service(buyer_id=str(buyer.id)))
        self.assertFalse(Buyer.objects.filter(id=buyer.id).exists())

    def test_delete_buyer_by_id_service_not_found(self):
        self.assertFalse(delete_buyer_by_id_service(buyer_id=uuid4()))

    def test_delete_buyer_by_id_service_invalid_uuid(self):
        self.assertFalse(delete_buyer_by_id_service(buyer_id="invalid"))

    def test_delete_buyer_by_id_service_already_deleted(self):
        buyer = BuyerFactory()
        buyer.delete()
        
        self.assertFalse(delete_buyer_by_id_service(buyer_id=buyer.id))