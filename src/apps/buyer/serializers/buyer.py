# buyers/serializers.py

from rest_framework import serializers
from src.apps.buyer.models.models import Buyer


class WriteBuyerSerializer(serializers.ModelSerializer):
    """
    Serializer for CREATE - Creating a new buyer
    """
    
    class Meta:
        model = Buyer
        fields = (
            "company",
            "name",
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
    
    def validate_phone(self, value):
        if value:
            cleaned = ''.join(filter(str.isdigit, value))
            if len(cleaned) < 10:
                raise serializers.ValidationError("Phone number must be at least 10 digits.")
            return cleaned
        return value
    
    def validate(self, data):
        if data.get('national_id') and data.get('company'):
            if Buyer.objects.filter(
                company=data['company'],
                national_id=data['national_id']
            ).exists():
                raise serializers.ValidationError({
                    'national_id': 'Buyer with this national ID already exists for this company.'
                })
        return data


class EditBuyerSerializer(serializers.ModelSerializer):
    """
    Serializer for UPDATE - Editing an existing buyer
    """
    
    class Meta:
        model = Buyer
        fields = (
            "name",
            "national_id",
            "economic_code",
            "address",
            "phone",
            "postal_code",
            "is_active",
        )
    
    def validate_national_id(self, value):
        if value and len(value) != 11:
            raise serializers.ValidationError("National ID must be exactly 11 digits.")
        return value
    
    def validate_phone(self, value):
        if value:
            cleaned = ''.join(filter(str.isdigit, value))
            if len(cleaned) < 10:
                raise serializers.ValidationError("Phone number must be at least 10 digits.")
            return cleaned
        return value
    
    def validate(self, data):
        instance = self.instance
        if data.get('national_id') and instance.company:
            if Buyer.objects.filter(
                company=instance.company,
                national_id=data['national_id']
            ).exclude(id=instance.id).exists():
                raise serializers.ValidationError({
                    'national_id': 'Buyer with this national ID already exists for this company.'
                })
        return data


class BuyerSerializer(serializers.ModelSerializer):
    """
    Serializer for READ - Displaying buyer information
    """
    
    company_name = serializers.CharField(source='company.company_name', read_only=True)
    
    class Meta:
        model = Buyer
        fields = (
            "id",
            "company",
            "company_name",
            "name",
            "national_id",
            "economic_code",
            "address",
            "phone",
            "postal_code",
            "is_active",
            "created_at",
            "updated_at",
        )