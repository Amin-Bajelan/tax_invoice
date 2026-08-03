from django.contrib import admin
from src.apps.first_invoice.models.first_invoice_item import FirstInvoiceItem


@admin.register(FirstInvoiceItem)
class FirstInvoiceItemAdmin(admin.ModelAdmin):
    
    list_display = [
        'description',
        'invoice',
        'quantity',
        'unit',
        'unit_price',
        'total_price',
        'created_at',
    ]
    
    search_fields = [
        'description',
        'invoice__invoice_number',
        'unit',
    ]
    
    list_filter = [
        'unit',
        'created_at',
        'invoice',
    ]
    
    readonly_fields = [
        'id',
        'created_at',
        'updated_at',
    ]
    
    ordering = ['-created_at']
    
    list_per_page = 20
    
    list_editable = [
        'quantity',
        'unit_price',
    ]
    
    fieldsets = (
        ('Main Information', {
            'fields': (
                'invoice',
                'description',
            ),
        }),
        ('Quantity and Price', {
            'fields': (
                ('quantity', 'unit'),
                ('unit_price', 'total_price'),
            ),
        }),
        ('System Dates', {
            'fields': (
                'id',
                'created_at',
                'updated_at',
            ),
            'classes': ('collapse',),
        }),
    )