from src.api.views.company.get_company import GetCompanyAPIView
from src.api.views.company.get_list_company import GetCompanyListAPIView
from src.api.views.company.create_company import CreateCompanyAPIView
from src.api.views.company.delete_company import DeleteCompanyAPIView
from src.api.views.company.update_company import UpdateCompanyAPIView

class CompanyAPIView(GetCompanyAPIView, DeleteCompanyAPIView, UpdateCompanyAPIView):
    pass