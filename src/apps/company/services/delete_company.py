from src.apps.company.selector.delete_company import delete_company


def delete_comany_service(company_id):
    deleted = delete_company(company_id=company_id)
    return deleted