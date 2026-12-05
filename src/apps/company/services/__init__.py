from src.apps.company.services.get_company import (
    get_company_by_id_service,
    get_list_companyby_user_id_service,
)
from src.apps.company.services.delete_company import delete_comany_service
from src.apps.company.services.create_company import create_company_service
from src.apps.company.services.update_company import update_company_service

# Backwards-compatible names used by API views.
delete_company = delete_comany_service
update_company = update_company_service
