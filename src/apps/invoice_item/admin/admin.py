# invoice_items/admin.py

from django.contrib import admin
from src.apps.invoice_item.models.models import InvoiceItem


@admin.register(InvoiceItem)
class InvoiceItemAdmin(admin.ModelAdmin):
    list_display = ['description', 'quantity', 'unit', 'unit_price', 'total_price', 'invoice_type']
    list_filter = ['unit']
    search_fields = ['description', 'first_invoice__invoice_number', 'second_invoice__invoice_number']
    readonly_fields = ['id', 'created_at', 'updated_at']
    autocomplete_fields = ['first_invoice', 'second_invoice']
    
    fieldsets = (
        (None, {'fields': ('description', 'quantity', 'unit', 'unit_price', 'total_price')}),
        (None, {'fields': ('first_invoice', 'second_invoice')}),
        (None, {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
    
    def invoice_type(self, obj):
        if obj.first_invoice:
            return 'First'
        elif obj.second_invoice:
            return 'Second'
        return '-'
    invoice_type.short_description = 'Invoice Type'