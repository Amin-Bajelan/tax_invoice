# invoice_items/serializers.py

from rest_framework import serializers
from decimal import Decimal

from src.apps.invoice_item.models.models import InvoiceItem


class InvoiceItemGetSerializer(serializers.ModelSerializer):
    """
    Serializer for GET operations (read-only)
    """
    
    first_invoice_number = serializers.CharField(
        source='first_invoice.invoice_number',
        read_only=True,
        default=None
    )
    second_invoice_number = serializers.CharField(
        source='second_invoice.invoice_number',
        read_only=True,
        default=None
    )
    
    class Meta:
        model = InvoiceItem
        fields = [
            'id',
            'first_invoice',
            'second_invoice',
            'first_invoice_number',
            'second_invoice_number',
            'description',
            'quantity',
            'unit',
            'unit_price',
            'total_price',
            'created_at',
            'updated_at',
        ]
        read_only_fields = '__all__'


class InvoiceItemPostSerializer(serializers.ModelSerializer):
    """
    Serializer for POST operations (create)
    """
    
    class Meta:
        model = InvoiceItem
        fields = [
            'first_invoice',
            'second_invoice',
            'description',
            'quantity',
            'unit',
            'unit_price',
            'total_price',
        ]
    
    def validate(self, data):
        """
        Validate that item belongs to exactly one invoice
        """
        first_invoice = data.get('first_invoice')
        second_invoice = data.get('second_invoice')
        
        if first_invoice and second_invoice:
            raise serializers.ValidationError(
                'Item cannot belong to both invoices'
            )
        
        if not first_invoice and not second_invoice:
            raise serializers.ValidationError(
                'Item must belong to an invoice'
            )
        
        # Validate total price
        quantity = data.get('quantity', Decimal('0'))
        unit_price = data.get('unit_price', Decimal('0'))
        total_price = data.get('total_price')
        
        expected_total = quantity * unit_price
        
        if total_price is not None:
            if abs(total_price - expected_total) > Decimal('0.01'):
                raise serializers.ValidationError({
                    'total_price': f'Total price should be {expected_total}'
                })
        else:
            data['total_price'] = expected_total
        
        return data
    
    def validate_description(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError('Description cannot be empty')
        return value.strip()
    
    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError('Quantity must be greater than zero')
        return value
    
    def validate_unit_price(self, value):
        if value <= 0:
            raise serializers.ValidationError('Unit price must be greater than zero')
        return value


class InvoiceItemUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for PUT/PATCH operations (update)
    """
    
    class Meta:
        model = InvoiceItem
        fields = [
            'description',
            'quantity',
            'unit',
            'unit_price',
            'total_price',
        ]
    
    def validate(self, data):
        """
        Validate update data and recalculate total price
        """
        instance = self.instance
        
        # Check if invoice is locked for editing
        if instance.first_invoice:
            if instance.first_invoice.status in ['sent', 'accepted']:
                raise serializers.ValidationError(
                    'Cannot update item. Invoice is already sent or accepted'
                )
        
        if instance.second_invoice:
            if hasattr(instance.second_invoice, 'status'):
                if instance.second_invoice.status in ['sent', 'accepted']:
                    raise serializers.ValidationError(
                        'Cannot update item. Invoice is already sent or accepted'
                    )
        
        # Recalculate total price
        quantity = data.get('quantity', instance.quantity)
        unit_price = data.get('unit_price', instance.unit_price)
        total_price = data.get('total_price')
        
        expected_total = quantity * unit_price
        
        if total_price is not None:
            if abs(total_price - expected_total) > Decimal('0.01'):
                raise serializers.ValidationError({
                    'total_price': f'Total price should be {expected_total}'
                })
        else:
            data['total_price'] = expected_total
        
        return data
    
    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError('Quantity must be greater than zero')
        return value
    
    def validate_unit_price(self, value):
        if value <= 0:
            raise serializers.ValidationError('Unit price must be greater than zero')
        return value