from src.apps.company.serializers.company import EditCompanySerializer, CompanySerializer
from src.static import SerializerErrors
from src.apps.company.models import Company
from django.shortcuts import get_object_or_404
from django.utils.translation import gettext_lazy as _


def update_company_service(id, data):
    """
    Update company based on the provided data
    
    Returns:
        tuple: (updated, company_data, errors)
    """
    errs = {}
    updated = False
    company_data = None
    
    company = get_object_or_404(Company, id=id, is_active=True)
    
    error_dict = SerializerErrors.Company.errors  
    serializer = EditCompanySerializer(
        instance=company,
        data=data,
        partial=True, 
    )
    
    if serializer.is_valid():
        instance = serializer.save()
        updated = True
        company_data = CompanySerializer(instance=instance, many=False).data
    else:
        errors = serializer.errors
        error_types = []
        
        for field in errors.keys():
            error_type = error_dict.get(
                field,
                _(f"COMPANY_SERIALIZER_INVALID_{field.upper()}")
            )
            error_types.append(error_type)
            
        errs["errors"] = errors
        errs["error_types"] = error_types
        
    return updated, company_data, errs