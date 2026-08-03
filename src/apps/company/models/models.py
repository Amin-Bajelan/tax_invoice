from uuid import uuid4
from django.db import models
from django.conf import settings
from django.core.validators import RegexValidator


class Company(models.Model):
    # Primary Key - Unique identifier using UUID
    id = models.UUIDField(
        primary_key=True,
        default=uuid4,
        editable=False
    )

    # Foreign Key - Links company to its owner
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="companies",
        verbose_name="company owner"
    )

    # Company Name - Main business identifier
    company_name = models.CharField(
        max_length=255,
        verbose_name="company name",
        db_index=True  # For faster searches
    )

    # National ID - 11-digit unique identifier
    national_id = models.CharField(
        max_length=11,
        unique=True,
        verbose_name="national id",
        help_text="11 numeric digits only",
        validators=[RegexValidator(r'^\d{11}$', 'National ID must be exactly 11 digits')]
    )

    # Economic Code - 12-digit unique identifier
    economic_code = models.CharField(
        max_length=12,
        unique=True,
        verbose_name="economic code",
        help_text="12 numeric digits only",
        validators=[RegexValidator(r'^\d{12}$', 'Economic code must be exactly 12 digits')]
    )

    # Address - Full business address
    address = models.TextField(
        verbose_name="address"
    )

    # Phone Number - Contact number
    phone = models.CharField(
        max_length=20,
        verbose_name="phone number",
        help_text="Example: 02112345678 or 09121234567"
    )

    # Postal Code - 10-digit code
    postal_code = models.CharField(
        max_length=10,
        verbose_name="postal code",
        help_text="10 numeric digits only",
        validators=[RegexValidator(r'^\d{10}$', 'Postal code must be exactly 10 digits')]
    )

    # Active Status - For soft delete
    is_active = models.BooleanField(
        default=True,
        verbose_name="active"
    )

    # Timestamps
    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        db_table = 'companies'
        verbose_name = 'company'
        verbose_name_plural = 'companies'
        
        # Indexes for better performance
        indexes = [
            models.Index(fields=['company_name']),
            models.Index(fields=['national_id']),
            models.Index(fields=['owner']),
            models.Index(fields=['is_active']),
        ]
        
        # Default ordering
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.company_name} - {self.national_id}"

    def save(self, *args, **kwargs):
        # Clean phone number: remove all non-digit characters
        if self.phone:
            self.phone = ''.join(filter(str.isdigit, self.phone))
        super().save(*args, **kwargs)