from django.contrib import admin
from src.apps.third_invoice.models.models import ThirdInvoice


@admin.register(ThirdInvoice)
class ThirdInvoiceAdmin(admin.ModelAdmin):
    list_display = (
        'invoice_number',
        'seller',
        'total_amount',
        'status',
        'transaction_datetime',
        'is_active',
    )
    
    list_filter = (
        'status',
        'is_active',
        'seller',
    )
    
    search_fields = (
        'invoice_number',
        'tracking_code',
        'terminal_number',
        'buyer_card_last_four',
    )
    
    ordering = ('-created_at',)
    
    readonly_fields = (
        'id',
        'created_at',
        'updated_at',
    )
    
    fieldsets = (
        ('factor information:', {
            'fields': (
                'seller',
                'invoice_number',
                'tracking_code',
                'terminal_number',
                'total_amount',
                'transaction_datetime',
            )
        }),
        ('card information', {
            'fields': (
                'buyer_card_last_four',
                'digital_signature',
            )
        }),
        ('situation', {
            'fields': (
                'status',
                'is_active',
            )
        }),
        ('date', {
            'fields': (
                'created_at',
                'updated_at',
            ),
        }),
    )
    
    list_per_page = 25
    list_editable = ('status',)
    date_hierarchy = 'transaction_datetime'