# first_invoice/admin.py

from django.contrib import admin
from django.utils.html import format_html
from src.apps.first_invoice.models.models import FirstInvoice


@admin.register(FirstInvoice)
class FirstInvoiceAdmin(admin.ModelAdmin):
    list_display = ['invoice_number', 'seller', 'buyer', 'total_amount', 'status', 'payment_method', 'issue_datetime']
    list_filter = ['status', 'payment_method', 'is_active']
    search_fields = ['invoice_number', 'seller__name', 'buyer__company_name']
    list_editable = ['status']
    readonly_fields = ['id', 'created_at', 'updated_at']
    autocomplete_fields = ['seller', 'buyer']
    ordering = ['-created_at']
    
    fieldsets = (
        (None, {'fields': ('invoice_number', 'issue_datetime', 'status', 'seller', 'buyer')}),
        (None, {'fields': ('payment_method', 'cash_amount', 'credit_amount', 'tax_rate', 'tax_amount', 'toll_amount', 'total_amount')}),
        (None, {'fields': ('digital_signature', 'is_active', 'created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('seller', 'buyer')