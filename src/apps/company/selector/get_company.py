from src.apps.company.models.models import Company
from typing import Union, Optional, List
from uuid import UUID


def get_company_by_id(company_id: Union[str, UUID]) -> Optional[Company]:
    if isinstance(company_id, str):
        try:
            company_id = UUID(company_id)
        except ValueError:
            return None

    try:
        return Company.objects.get(
            id=company_id,
            is_active=True
        )
    except Company.DoesNotExist:
        return None
    

def get_user_companys_by_id(user_id: Union[str, UUID]) -> Optional[List[Company]]:
    if isinstance(user_id, str):
        try:
            user_id = UUID(user_id)
        except ValueError:
            return None
    return Company.objects.filter(
        owner_id=user_id,
        is_active=True
    ).only(
        "id",
        "company_name",
        "national_id",
        "economic_code",
        "address",
        "phone",
        "postal_code",
    )