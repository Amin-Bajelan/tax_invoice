from src.apps.company.selector.get_company import get_user_companys_by_id, get_company_by_id
from src.apps.company.serializers.company import CompanySerializer


def get_company_by_id_service(company_id):
    company = get_company_by_id(company_id=company_id)
    if not company:
        return None
    return CompanySerializer(instace=company, many=False).data


def get_list_companyby_user_id_service(user_id):
    companys = get_user_companys_by_id(user_id=user_id)
    if not companys:
        return None
    return CompanySerializer(instance=companys, many=True).data


