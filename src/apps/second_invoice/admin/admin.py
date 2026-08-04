# second_invoice/admin.py

from django.contrib import admin
from django.utils.html import format_html
from src.apps.second_invoice.models.models import SecondInvoice


@admin.register(SecondInvoice)
class SecondInvoiceAdmin(admin.ModelAdmin):
    list_display = ['invoice_number', 'seller', 'buyer', 'total_amount', 'status_badge', 'payment_method', 'issue_datetime']
    list_filter = ['status', 'payment_method', 'is_active']
    search_fields = ['invoice_number', 'seller__name', 'buyer__company_name']
    list_editable = ['status']
    readonly_fields = ['id', 'created_at', 'updated_at']
    autocomplete_fields = ['seller', 'buyer']
    ordering = ['-created_at']
    
    fieldsets = (
        (None, {'fields': ('invoice_number', 'issue_datetime', 'status', 'seller', 'buyer')}),
        (None, {'fields': ('payment_method', 'tax_rate', 'tax_amount', 'total_amount')}),
        (None, {'fields': ('digital_signature', 'is_active', 'created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
    
    actions = ['make_draft', 'make_sent', 'make_accepted', 'make_rejected', 'make_cancelled']
    
    def status_badge(self, obj):
        colors = {'draft': '#6c757d', 'sent': '#007bff', 'accepted': '#28a745', 'rejected': '#dc3545', 'cancelled': '#fd7e14'}
        return format_html('<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 12px;">{}</span>', colors.get(obj.status, '#6c757d'), obj.status.capitalize())
    status_badge.short_description = 'Status'
    
    def make_draft(self, request, queryset):
        queryset.update(status='draft')
    make_draft.short_description = 'Set Draft'
    
    def make_sent(self, request, queryset):
        queryset.update(status='sent')
    make_sent.short_description = 'Set Sent'
    
    def make_accepted(self, request, queryset):
        queryset.update(status='accepted')
    make_accepted.short_description = 'Set Accepted'
    
    def make_rejected(self, request, queryset):
        queryset.update(status='rejected')
    make_rejected.short_description = 'Set Rejected'
    
    def make_cancelled(self, request, queryset):
        queryset.update(status='cancelled')
    make_cancelled.short_description = 'Set Cancelled'