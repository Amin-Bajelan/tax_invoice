from src.apps.company.serializers import WriteCompanySerializer, CompanySerializer
from src.static import SerializerErrors


def create_company_service(data):
    """
    Create company based on the provided data
    """
    errs = {}
    created = False
    company_data = None

    error_dict = SerializerErrors.CreateCompany.errors
    serializer = WriteCompanySerializer(data=data, partial=True)
    
    if serializer.is_valid():
        instance = serializer.save()
        created = True
        company_data = CompanySerializer(instance=instance, many=False).data
    else:
        errors = serializer.errors
        error_types = []
        
        for field, field_errors in errors.items():
            # Get translated error message or use a fallback
            error_type = error_dict.get(field, f"INVALID_{field.upper()}")
            error_types.append(error_type)
            
        errs["errors"] = errors
        errs["error_types"] = error_types  # Changed from 'error_type' to 'error_types' for consistency
        
    return created, company_data, errs