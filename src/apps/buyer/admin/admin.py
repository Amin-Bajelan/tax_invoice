# buyers/admin.py

from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from src.apps.buyer.models.models import Buyer


@admin.register(Buyer)
class BuyerAdmin(admin.ModelAdmin):
    """
    Admin configuration for Buyer model
    """
    
    # Fields to display in list view
    list_display = [
        'name',
        'company',
        'national_id',
        'phone',
        'is_active',
        'created_at',
        'view_company_link',  # Custom method
    ]
    
    # Fields to search
    search_fields = [
        'name',
        'national_id',
        'economic_code',
        'phone',
        'address',
        'company__company_name',  # Search by company name
        'company__national_id',   # Search by company national ID
    ]
    
    # Fields to filter by (sidebar)
    list_filter = [
        'is_active',
        'created_at',
        'updated_at',
        'company',  # Filter by company
    ]
    
    # Default ordering
    ordering = ['-created_at']
    
    # Number of items per page
    list_per_page = 25
    
    # Fields that can be edited directly in list view
    list_editable = [
        'is_active',
        'phone',
    ]
    
    # Fields to display as links
    list_display_links = [
        'name',
        'national_id',
    ]
    
    # Date hierarchy for navigation
    date_hierarchy = 'created_at'
    
    # Fields to show in detail view (grouped)
    fieldsets = (
        ('Company & Buyer Information', {
            'fields': (
                'company',
                'name',
            )
        }),
        ('Identification Details', {
            'fields': (
                'national_id',
                'economic_code',
            )
        }),
        ('Contact Information', {
            'fields': (
                'address',
                'phone',
                'postal_code',
            )
        }),
        ('Status', {
            'fields': (
                'is_active',
            )
        }),
        ('System Information', {
            'fields': (
                'id',
                'created_at',
                'updated_at',
            ),
            'classes': ('collapse',)  # Collapsible section
        }),
    )
    
    # Read-only fields
    readonly_fields = [
        'id',
        'created_at',
        'updated_at',
    ]
    
    # Actions for bulk operations
    actions = [
        'activate_buyers',
        'deactivate_buyers',
        'delete_selected',
    ]
    
    # Inline editing (optional - if you want to edit buyers from company admin)
    # This is useful if you want to add buyers directly from company admin page
    # Uncomment if needed:
    # class BuyerInline(admin.TabularInline):
    #     model = Buyer
    #     extra = 1
    #     fields = ['name', 'national_id', 'phone', 'is_active']
    #     show_change_link = True
    
    # Custom methods for list display
    @admin.display(description='Company')
    def view_company_link(self, obj):
        """Create a link to view the company details"""
        url = reverse('admin:companies_company_change', args=[obj.company.id])
        return format_html('<a href="{}">{}</a>', url, obj.company.company_name)
    
    @admin.display(description='Active Status', boolean=True)
    def active_status(self, obj):
        """Display active status as a boolean icon"""
        return obj.is_active
    
    @admin.display(description='Phone')
    def clean_phone(self, obj):
        """Display cleaned phone number"""
        return obj.phone if obj.phone else '-'
    
    # Custom actions
    @admin.action(description='Activate selected buyers')
    def activate_buyers(self, request, queryset):
        """Bulk activate buyers"""
        count = queryset.update(is_active=True)
        self.message_user(request, f'{count} buyer(s) activated successfully.')
    
    @admin.action(description='Deactivate selected buyers')
    def deactivate_buyers(self, request, queryset):
        """Bulk deactivate buyers"""
        count = queryset.update(is_active=False)
        self.message_user(request, f'{count} buyer(s) deactivated successfully.')
    
    # Override save method to show message
    def save_model(self, request, obj, form, change):
        """Custom save with success message"""
        super().save_model(request, obj, form, change)
        action = 'updated' if change else 'created'
        self.message_user(request, f'Buyer "{obj.name}" {action} successfully.')
    
    # Customize delete confirmation
    def delete_queryset(self, request, queryset):
        """Custom delete with confirmation message"""
        count = queryset.count()
        names = list(queryset.values_list('name', flat=True)[:3])
        super().delete_queryset(request, queryset)
        message = f'{count} buyer(s) deleted successfully.'
        if names:
            message += f' (e.g., {", ".join(names)})'
        self.message_user(request, message)
    
    # Get the company name in the list display
    def get_queryset(self, request):
        """Optimize queries with select_related"""
        return super().get_queryset(request).select_related('company')
    
    # Custom list display for better formatting
    @admin.display(description='Company Name')
    def company_name(self, obj):
        """Display company name"""
        return obj.company.company_name
    
    # Add company_name to list_display if needed
    # list_display = ['name', 'company_name', ...]