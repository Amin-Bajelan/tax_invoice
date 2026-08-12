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
        extra_kwargs = {
            'national_id': {'required': False, 'allow_null': True},
            'economic_code': {'required': False, 'allow_null': True},
            'phone': {'required': False, 'allow_null': True},
        }
    
    def validate_phone(self, value):
        if value:
            cleaned = ''.join(filter(str.isdigit, value))
            if len(cleaned) < 10 or len(cleaned) > 11:
                raise serializers.ValidationError(
                    "Phone number must be between 10 and 11 digits."
                )
            return cleaned
        return value
    
    def validate(self, data):
        # Check unique constraint for national_id per company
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
        extra_kwargs = {
            'national_id': {'required': False, 'allow_null': True},
            'economic_code': {'required': False, 'allow_null': True},
            'phone': {'required': False, 'allow_null': True},
        }
    
    def validate_phone(self, value):
        if value:
            cleaned = ''.join(filter(str.isdigit, value))
            if len(cleaned) < 10 or len(cleaned) > 11:
                raise serializers.ValidationError(
                    "Phone number must be between 10 and 11 digits."
                )
            return cleaned
        return value
    
    def validate(self, data):
        instance = self.instance
        if not instance:
            return data
            
        # Check unique constraint for national_id per company (excluding current instance)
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
    
    company_name = serializers.CharField(
        source='company.company_name', 
        read_only=True
    )
    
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
        read_only_fields = ("id", "created_at", "updated_at")