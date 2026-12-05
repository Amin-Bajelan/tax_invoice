# second_invoice/serializers.py

from rest_framework import serializers
from django.utils import timezone
from decimal import Decimal

from src.apps.second_invoice.models.models import SecondInvoice


class SecondInvoiceGetSerializer(serializers.ModelSerializer):
    """
    Serializer for GET operations (read-only)
    """
    
    seller_name = serializers.CharField(
        source='seller.company_name',
        read_only=True
    )
    buyer_name = serializers.CharField(
        source='buyer.name',
        read_only=True,
        default=None
    )
    status_display = serializers.CharField(
        source='get_status_display',
        read_only=True
    )
    payment_method_display = serializers.CharField(
        source='get_payment_method_display',
        read_only=True
    )
    
    class Meta:
        model = SecondInvoice
        fields = [
            'id',
            'seller',
            'seller_name',
            'buyer',
            'buyer_name',
            'invoice_number',
            'issue_datetime',
            'payment_method',
            'payment_method_display',
            'tax_rate',
            'tax_amount',
            'total_amount',
            'digital_signature',
            'status',
            'status_display',
            'is_active',
            'created_at',
            'updated_at',
        ]
        read_only_fields = '__all__'


class SecondInvoicePostSerializer(serializers.ModelSerializer):
    """
    Serializer for POST operations (create)
    """
    
    class Meta:
        model = SecondInvoice
        fields = [
            'seller',
            'buyer',
            'invoice_number',
            'issue_datetime',
            'payment_method',
            'tax_rate',
            'tax_amount',
            'total_amount',
            'digital_signature',
            'status',
        ]
    
    def validate(self, data):
        """
        Validate invoice data
        """
        seller = data.get('seller')
        buyer = data.get('buyer')
        if seller and buyer and buyer.company_id != seller.id:
            raise serializers.ValidationError({'buyer': 'Buyer must belong to the seller company.'})

        # Validate issue datetime is not in future
        issue_datetime = data.get('issue_datetime')
        if issue_datetime and issue_datetime > timezone.now():
            raise serializers.ValidationError({
                'issue_datetime': 'Issue datetime cannot be in the future'
            })
        
        # Validate tax amount
        tax_rate = data.get('tax_rate', Decimal('0'))
        tax_amount = data.get('tax_amount', Decimal('0'))
        total_amount = data.get('total_amount', Decimal('0'))
        
        # Calculate subtotal (total - tax)
        subtotal = total_amount - tax_amount
        
        # Check if tax amount matches tax rate
        expected_tax = subtotal * (tax_rate / Decimal('100'))
        if abs(tax_amount - expected_tax) > Decimal('0.01'):
            raise serializers.ValidationError({
                'tax_amount': f'Tax amount should be approximately {expected_tax} based on {tax_rate}% rate'
            })
        
        # Validate total amount
        if total_amount <= 0:
            raise serializers.ValidationError({
                'total_amount': 'Total amount must be greater than zero'
            })
        
        return data
    
    def validate_invoice_number(self, value):
        """
        Validate invoice number is unique
        """
        if not value or not value.strip():
            raise serializers.ValidationError('Invoice number cannot be empty')
        
        # Check uniqueness
        if SecondInvoice.objects.filter(invoice_number=value).exists():
            raise serializers.ValidationError('Invoice number already exists')
        
        return value.strip()
    
    def validate_tax_rate(self, value):
        """
        Validate tax rate is between 0 and 100
        """
        if value < 0 or value > 100:
            raise serializers.ValidationError('Tax rate must be between 0 and 100')
        return value


class SecondInvoiceUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for PUT/PATCH operations (update)
    """
    
    class Meta:
        model = SecondInvoice
        fields = [
            'buyer',
            'invoice_number',
            'issue_datetime',
            'payment_method',
            'tax_rate',
            'tax_amount',
            'total_amount',
            'digital_signature',
            'status',
        ]
    
    def validate(self, data):
        """
        Validate update data
        """
        instance = self.instance
        
        # Check if invoice can be updated
        if instance.status in ['accepted', 'cancelled']:
            raise serializers.ValidationError(
                f'Cannot update invoice with status "{instance.status}"'
            )
        if instance.status == 'sent' and set(data) - {'status'}:
            raise serializers.ValidationError(
                'A sent invoice can only change its status.'
            )
        
        buyer = data.get('buyer')
        if buyer and buyer.company_id != instance.seller_id:
            raise serializers.ValidationError({'buyer': 'Buyer must belong to the seller company.'})

        # Validate issue datetime
        issue_datetime = data.get('issue_datetime')
        if issue_datetime and issue_datetime > timezone.now():
            raise serializers.ValidationError({
                'issue_datetime': 'Issue datetime cannot be in the future'
            })
        
        # Validate tax amount if tax-related fields are updated
        tax_rate = data.get('tax_rate', instance.tax_rate)
        tax_amount = data.get('tax_amount', instance.tax_amount)
        total_amount = data.get('total_amount', instance.total_amount)
        
        subtotal = total_amount - tax_amount
        expected_tax = subtotal * (tax_rate / Decimal('100'))
        
        if abs(tax_amount - expected_tax) > Decimal('0.01'):
            raise serializers.ValidationError({
                'tax_amount': f'Tax amount should be approximately {expected_tax} based on {tax_rate}% rate'
            })
        
        # Validate total amount
        if total_amount <= 0:
            raise serializers.ValidationError({
                'total_amount': 'Total amount must be greater than zero'
            })
        
        # Check invoice number uniqueness (if changed)
        invoice_number = data.get('invoice_number')
        if invoice_number and invoice_number != instance.invoice_number:
            if SecondInvoice.objects.filter(invoice_number=invoice_number).exists():
                raise serializers.ValidationError({
                    'invoice_number': 'Invoice number already exists'
                })
        
        return data
    
    def validate_status(self, value):
        """
        Validate status transition
        """
        instance = self.instance
        
        # Define allowed transitions
        allowed_transitions = {
            'draft': ['sent', 'cancelled'],
            'sent': ['accepted', 'rejected', 'cancelled'],
            'accepted': ['cancelled'],
            'rejected': ['draft'],
            'cancelled': [],
        }
        
        if instance.status not in allowed_transitions:
            raise serializers.ValidationError(f'Invalid status: {instance.status}')
        
        if value not in allowed_transitions[instance.status]:
            raise serializers.ValidationError(
                f'Cannot transition from "{instance.status}" to "{value}"'
            )
        
        return value

# Service-layer aliases used by the API and service modules.
WriteSecondInvoiceSerializer = SecondInvoicePostSerializer
EditSecondInvoiceSerializer = SecondInvoiceUpdateSerializer
