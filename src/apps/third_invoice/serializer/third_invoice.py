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
        exclude = (
            "id",
            "created_at",
            "updated_at",
            "is_active",
        )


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