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
    

    def validate(self, data):
        from django.utils import timezone
        from decimal import Decimal
        instance = self.instance
        if instance and instance.status in ("accepted", "cancelled"):
            raise serializers.ValidationError("This invoice is locked and cannot be edited.")
        if instance and instance.status == "sent" and set(data) - {"status"}:
            raise serializers.ValidationError("A sent invoice can only change its status.")
        if instance and "status" in data:
            allowed = {
                "draft": {"sent", "cancelled"},
                "sent": {"accepted", "rejected", "cancelled"},
                "accepted": {"cancelled"},
                "rejected": {"draft"},
                "cancelled": set(),
            }
            if data["status"] not in allowed.get(instance.status, set()):
                raise serializers.ValidationError({"status": "Invalid invoice status transition."})
        seller = data.get("seller")
        buyer = data.get("buyer")
        if seller and buyer and buyer.company_id != seller.id:
            raise serializers.ValidationError({"buyer": "Buyer must belong to the seller company."})
        issue_datetime = data.get("issue_datetime", instance.issue_datetime if instance else None)
        if issue_datetime and issue_datetime > timezone.now():
            raise serializers.ValidationError({"issue_datetime": "Issue datetime cannot be in the future."})
        payment_method = data.get("payment_method", instance.payment_method if instance else None)
        cash = data.get("cash_amount", instance.cash_amount if instance else Decimal("0"))
        credit = data.get("credit_amount", instance.credit_amount if instance else Decimal("0"))
        if cash < 0 or credit < 0:
            raise serializers.ValidationError("Payment amounts cannot be negative.")
        if payment_method == "cash" and credit != 0:
            raise serializers.ValidationError({"credit_amount": "Cash payment cannot include credit amount."})
        if payment_method == "credit" and cash != 0:
            raise serializers.ValidationError({"cash_amount": "Credit payment cannot include cash amount."})
        if payment_method == "mixed" and (cash <= 0 or credit <= 0):
            raise serializers.ValidationError("Mixed payment requires positive cash and credit amounts.")
        return data


    def validate_tax_rate(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError("Tax rate must be between 0 and 100.")
        return value

    def validate_invoice_number(self, value):
        if value and FirstInvoice.objects.filter(invoice_number=value).exists():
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
    

    def validate(self, data):
        from django.utils import timezone
        from decimal import Decimal
        instance = self.instance
        if instance and instance.status in ("accepted", "cancelled"):
            raise serializers.ValidationError("This invoice is locked and cannot be edited.")
        if instance and instance.status == "sent" and set(data) - {"status"}:
            raise serializers.ValidationError("A sent invoice can only change its status.")
        if instance and "status" in data:
            allowed = {
                "draft": {"sent", "cancelled"},
                "sent": {"accepted", "rejected", "cancelled"},
                "accepted": {"cancelled"},
                "rejected": {"draft"},
                "cancelled": set(),
            }
            if data["status"] not in allowed.get(instance.status, set()):
                raise serializers.ValidationError({"status": "Invalid invoice status transition."})
        buyer = data.get("buyer")
        if buyer and buyer.company_id != instance.seller_id:
            raise serializers.ValidationError({"buyer": "Buyer must belong to the seller company."})
        issue_datetime = data.get("issue_datetime", instance.issue_datetime if instance else None)
        if issue_datetime and issue_datetime > timezone.now():
            raise serializers.ValidationError({"issue_datetime": "Issue datetime cannot be in the future."})
        payment_method = data.get("payment_method", instance.payment_method if instance else None)
        cash = data.get("cash_amount", instance.cash_amount if instance else Decimal("0"))
        credit = data.get("credit_amount", instance.credit_amount if instance else Decimal("0"))
        if cash < 0 or credit < 0:
            raise serializers.ValidationError("Payment amounts cannot be negative.")
        if payment_method == "cash" and credit != 0:
            raise serializers.ValidationError({"credit_amount": "Cash payment cannot include credit amount."})
        if payment_method == "credit" and cash != 0:
            raise serializers.ValidationError({"cash_amount": "Credit payment cannot include cash amount."})
        if payment_method == "mixed" and (cash <= 0 or credit <= 0):
            raise serializers.ValidationError("Mixed payment requires positive cash and credit amounts.")
        return data


    def validate_tax_rate(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError("Tax rate must be between 0 and 100.")
        return value

    def validate_invoice_number(self, value):
        if value and self.instance:
            if FirstInvoice.objects.filter(invoice_number=value).exclude(id=self.instance.id).exists():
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