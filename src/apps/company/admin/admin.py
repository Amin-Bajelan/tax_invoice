from django.contrib import admin
from src.apps.company.models.models import Company
# Register your models here.


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    """
    Simple admin configuration for Company model
    """
    
    # Fields to display in list
    list_display = [
        'company_name',
        'national_id',
        'economic_code',
        'owner',
        'phone',
        'is_active',
        'created_at',
    ]
    
    # Searchable fields
    search_fields = [
        'company_name',
        'national_id',
        'economic_code',
        'phone',
    ]
    
    # Filter options
    list_filter = [
        'is_active',
        'created_at',
        'owner',
    ]
    
    # Default ordering
    ordering = ['-created_at']
    
    # Editable fields in list
    list_editable = ['is_active']
    
    # Clickable links
    list_display_links = ['company_name']
    
    # Fields to show in detail view
    fieldsets = (
        ('Basic Information', {
            'fields': (
                'company_name',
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
        ('Owner & Status', {
            'fields': (
                'owner',
                'is_active',
            )
        }),
        ('System Info', {
            'fields': (
                'created_at',
                'updated_at',
            ),
            'classes': ('collapse',)
        }),
    )
    
    # Read-only fields
    readonly_fields = ['created_at', 'updated_at']
