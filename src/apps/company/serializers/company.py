# companies/serializers.py

from rest_framework import serializers
from src.apps.company.models.models import Company


class WriteCompanySerializer(serializers.ModelSerializer):
    """
    Serializer for CREATE - Creating a new company
    """
    
    class Meta:
        model = Company
        fields = (
            "owner",
            "company_name",
            "national_id",
            "economic_code",
            "address",
            "phone",
            "postal_code",
        )
    
    def validate_national_id(self, value):
        if value and len(value) != 11:
            raise serializers.ValidationError("National ID must be exactly 11 digits.")
        if value and not value.isdigit():
            raise serializers.ValidationError("National ID must contain only digits.")
        return value
    
    def validate_economic_code(self, value):
        if value and len(value) != 12:
            raise serializers.ValidationError("Economic code must be exactly 12 digits.")
        if value and not value.isdigit():
            raise serializers.ValidationError("Economic code must contain only digits.")
        return value


class EditCompanySerializer(serializers.ModelSerializer):
    """
    Serializer for UPDATE - Editing an existing company
    """
    
    class Meta:
        model = Company
        fields = (
            "company_name",
            "national_id",
            "economic_code",
            "address",
            "phone",
            "postal_code",
            "is_active",
        )
    
    def validate_national_id(self, value):
        if not value.isdigit() or len(value) != 11:
            raise serializers.ValidationError("National ID must contain exactly 11 digits.")
        return value

    def validate_economic_code(self, value):
        if not value.isdigit() or len(value) != 12:
            raise serializers.ValidationError("Economic code must contain exactly 12 digits.")
        return value


class CompanySerializer(serializers.ModelSerializer):
    """
    Serializer for READ - Displaying company information
    """
    
    class Meta:
        model = Company
        fields = (
            "id",
            "owner",
            "company_name",
            "national_id",
            "economic_code",
            "address",
            "phone",
            "postal_code",
            "is_active",
            "created_at",
            "updated_at",
        )