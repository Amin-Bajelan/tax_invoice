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
            raise ValidationError(
                _("Invalid UUID format: %(value)s"),
                params={"value": company_id},
                code="invalid_uuid",
            )

    try:
        company = Company.objects.get(id=company_id)
    except Company.DoesNotExist:
        return False

    company.delete()
    return True