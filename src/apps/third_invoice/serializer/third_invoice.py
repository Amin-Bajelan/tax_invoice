from rest_framework import serializers
from src.apps.third_invoice.models.models import ThirdInvoice


class WriteThirdInvoiceSerializer(serializers.ModelSerializer):
    """
    Serializer for CREATE - Creating third invoices
    """

    class Meta:
        model = ThirdInvoice
        exclude = (
            "id",
            "created_at",
            "updated_at",
            "is_active",
        )


class EditThirdInvoiceSerializer(serializers.ModelSerializer):
    """
    Serializer for UPDATE - Editing third invoices
    """

    class Meta:
        model = ThirdInvoice
        fields = (
            "terminal_number", "invoice_number", "transaction_datetime",
            "tracking_code", "total_amount", "buyer_card_last_four",
            "digital_signature", "status",
        )

    def validate(self, data):
        from django.utils import timezone
        instance = self.instance
        if instance and instance.status in ("sent", "accepted", "cancelled"):
            raise serializers.ValidationError("This invoice is locked and cannot be edited.")
        transaction_datetime = data.get("transaction_datetime", instance.transaction_datetime if instance else None)
        if transaction_datetime and transaction_datetime > timezone.now():
            raise serializers.ValidationError({"transaction_datetime": "Transaction datetime cannot be in the future."})
        return data


class ThirdInvoiceSerializer(serializers.ModelSerializer):
    """
    Serializer for READ - Displaying third invoices
    """

    class Meta:
        model = ThirdInvoice
        fields = (
            "id",
            "seller",
            "terminal_number",
            "invoice_number",
            "transaction_datetime",
            "tracking_code",
            "total_amount",
            "buyer_card_last_four",
            "digital_signature",
            "status",
            "created_at",
            "updated_at",
        )