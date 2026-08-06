from src.apps.company.models.models import Company

from typing import Union, Optional
from django.utils.translation import gettext_lazy as _
from django.core.exceptions import ValidationError

from uuid import UUID



def get_company_by_id(company_id: Union[str, UUID]) -> Optional[Company]:

    if isinstance(company_id, str):
        try:
            company_id = UUID(company_id)

        except ValueError:
            raise ValidationError(
                _("Invalid UUID format: %(value)s"),
                params={
                    "value": company_id
                },
                code="invalid_uuid"
            )


    try:
        return Company.objects.get(
            id=company_id,
            is_active=True
        )

    except Company.DoesNotExist:
        return None