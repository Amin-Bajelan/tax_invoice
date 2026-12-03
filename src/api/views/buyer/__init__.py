from src.api.views.buyer.get_buyer import GetBuyerAPIView
from src.api.views.buyer.get_list_buyer import GetBuyerListAPIView
from src.api.views.buyer.create_buyer import CreateBuyerAPIView
from src.api.views.buyer.delete_buyer import DeleteBuyerAPIView
from src.api.views.buyer.update_buyer import UpdateBuyerAPIView

class BuyerAPIView(GetBuyerListAPIView, DeleteBuyerAPIView, UpdateBuyerAPIView):
    pass