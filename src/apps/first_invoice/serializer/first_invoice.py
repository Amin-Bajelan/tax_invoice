# first_invoice/serializers.py

from rest_framework import serializers
from src.apps.first_invoice.models import FirstInvoice
from src.apps.company.serializers.company import CompanySerializer
from src.apps.buyer.serializers.buyer import BuyerSerializer


class WriteFirstInvoiceSerializer(serializers.ModelSerializer):
    """
    Serializer for CREATE - Creating a new first invoice
    """
    
    class Meta:
        model = FirstInvoice
        fields = (
            "seller",
            "buyer",
            "invoice_number",
            "issue_datetime",
            "payment_method",
            "cash_amount",
            "credit_amount",
            "tax_rate",
            "tax_amount",
            "toll_amount",
            "total_amount",
            "digital_signature",
            "status",
        )
    
    def validate_invoice_number(self, value):
        if value and FirstInvoice.objects.filter(
            invoice_number=value,
            is_active=True
        ).exists():
            raise serializers.ValidationError(
                "Invoice number already exists. Please use a unique number."
            )
        return value


class EditFirstInvoiceSerializer(serializers.ModelSerializer):
    """
    Serializer for UPDATE - Editing an existing first invoice
    """
    
    class Meta:
        model = FirstInvoice
        fields = (
            "buyer",
            "invoice_number",
            "issue_datetime",
            "payment_method",
            "cash_amount",
            "credit_amount",
            "tax_rate",
            "tax_amount",
            "toll_amount",
            "total_amount",
            "digital_signature",
            "status",
            "is_active",
        )
    
    def validate_invoice_number(self, value):
        if value and self.instance:
            if FirstInvoice.objects.filter(
                invoice_number=value,
                is_active=True
            ).exclude(id=self.instance.id).exists():
                raise serializers.ValidationError(
                    "Invoice number already exists. Please use a unique number."
                )
        return value


class FirstInvoiceSerializer(serializers.ModelSerializer):
    """
    Serializer for READ - Displaying first invoice information
    """
    
    seller = CompanySerializer(read_only=True)
    buyer = BuyerSerializer(read_only=True)
    payment_method_display = serializers.CharField(
        source='get_payment_method_display',
        read_only=True
    )
    status_display = serializers.CharField(
        source='get_status_display',
        read_only=True
    )
    
    class Meta:
        model = FirstInvoice
        fields = (
            "id",
            "seller",
            "buyer",
            "invoice_number",
            "issue_datetime",
            "payment_method",
            "payment_method_display",
            "cash_amount",
            "credit_amount",
            "tax_rate",
            "tax_amount",
            "toll_amount",
            "total_amount",
            "digital_signature",
            "status",
            "status_display",
            "is_active",
            "created_at",
            "updated_at",
        )