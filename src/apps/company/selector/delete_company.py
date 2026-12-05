from typing import Union
from uuid import UUID

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

from src.apps.company.models.models import Company


def delete_company(company_id: Union[str, UUID]) -> bool:
    if isinstance(company_id, str):
        try:
            company_id = UUID(company_id)
        except ValueError:
            return False

    try:
        company = Company.objects.get(is_active=True, id=company_id)
    except Company.DoesNotExist:
        return False

    company.is_active = False
    company.save(update_fields=["is_active", "updated_at"])
    return True