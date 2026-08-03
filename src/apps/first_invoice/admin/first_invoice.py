from django.contrib import admin
from src.apps.first_invoice.models.models import FirstInvoice


@admin.register(FirstInvoice)
class FirstInvoiceAdmin(admin.ModelAdmin):
    
    list_display = [
        'invoice_number',
        'seller',
        'buyer',
        'issue_datetime',
        'total_amount',
        'status',
        'is_active',
        'created_at',
    ]
    
    search_fields = [
        'invoice_number',
        'seller__company_name',
        'buyer__name',
    ]
    
    list_filter = [
        'status',
        'payment_method',
        'is_active',
        'issue_datetime',
    ]
    
    readonly_fields = [
        'id',
        'created_at',
        'updated_at',
    ]
    
    ordering = ['-created_at']
    
    list_per_page = 20
    
    list_editable = [
        'status',
        'is_active',
    ]
    
    fieldsets = (
        ('Main Information', {
            'fields': (
                'invoice_number',
                'seller',
                'buyer',
                'issue_datetime',
            ),
        }),
        ('Amounts and Tax', {
            'fields': (
                ('cash_amount', 'credit_amount'),
                ('tax_rate', 'tax_amount'),
                'toll_amount',
                'total_amount',
            ),
        }),
        ('Additional Information', {
            'fields': (
                'payment_method',
                'digital_signature',
                'status',
                'is_active',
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
    
    actions = [
        'mark_as_sent',
        'mark_as_accepted',
        'mark_as_rejected',
        'mark_as_cancelled',
    ]
    
    def mark_as_sent(self, request, queryset):
        updated = queryset.update(status='sent')
        self.message_user(request, f'{updated} invoice(s) marked as "Sent".')
    mark_as_sent.short_description = 'Mark selected as "Sent"'
    
    def mark_as_accepted(self, request, queryset):
        updated = queryset.update(status='accepted')
        self.message_user(request, f'{updated} invoice(s) marked as "Accepted".')
    mark_as_accepted.short_description = 'Mark selected as "Accepted"'
    
    def mark_as_rejected(self, request, queryset):
        updated = queryset.update(status='rejected')
        self.message_user(request, f'{updated} invoice(s) marked as "Rejected".')
    mark_as_rejected.short_description = 'Mark selected as "Rejected"'
    
    def mark_as_cancelled(self, request, queryset):
        updated = queryset.update(status='cancelled')
        self.message_user(request, f'{updated} invoice(s) marked as "Cancelled".')
    mark_as_cancelled.short_description = 'Mark selected as "Cancelled"'