from rest_framework import serializers

from src.apps.invoice_item.models import InvoiceItem


class WriteInvoiceItemSerializer(serializers.ModelSerializer):
    """
    Serializer for CREATE - Creating invoice items
    """

    class Meta:
        model = InvoiceItem
        exclude = (
            "id",
            "created_at",
            "updated_at",
            "first_invoice",
            "second_invoice",
        )


class EditInvoiceItemSerializer(serializers.ModelSerializer):
    """
    Serializer for UPDATE - Editing invoice items
    """

    class Meta:
        model = InvoiceItem
        exclude = (
            "id",
            "created_at",
            "updated_at",
            "first_invoice",
            "second_invoice",
        )


class InvoiceItemSerializer(serializers.ModelSerializer):
    """
    Serializer for READ - Displaying invoice items
    """

    class Meta:
        model = InvoiceItem
        fields = (
            "id",
            "description",
            "quantity",
            "unit",
            "unit_price",
            "total_price",
            "created_at",
            "updated_at",
        )