from uuid import uuid4
from django.db import models
from django.core.validators import RegexValidator



class Buyer(models.Model):
    """
    Buyer model - Customers who purchase from companies
    """
    id = models.UUIDField(
        primary_key=True,
        default=uuid4,
        editable=False
    )
    
    company = models.ForeignKey(
        "companies.Company",
        on_delete=models.CASCADE,
        related_name="buyers",
        verbose_name="company",
        db_index=True
    )

    name = models.CharField(
        max_length=255,
        verbose_name="buyer name",
        db_index=True
    )

    national_id = models.CharField(
        max_length=11,
        null=True,
        blank=True,
        verbose_name="national id",
        help_text="11 numeric digits (optional)",
        validators=[RegexValidator(r'^\d{11}$', 'Must be exactly 11 digits')]
    )

    economic_code = models.CharField(
        max_length=12,
        null=True,
        blank=True,
        verbose_name="economic code",
        help_text="12 numeric digits (optional)",
        validators=[RegexValidator(r'^\d{12}$', 'Must be exactly 12 digits')]
    )

    address = models.TextField(
        null=True,
        blank=True,
        verbose_name="address"
    )

    phone = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        verbose_name="phone number",
        help_text="Example: 02112345678 or 09121234567"
    )

    postal_code = models.CharField(
        max_length=10,
        null=True,
        blank=True,
        verbose_name="postal code",
        help_text="10 numeric digits (optional)",
        validators=[RegexValidator(r'^\d{10}$', 'Must be exactly 10 digits')]
    )

    is_active = models.BooleanField(
    default=True,
    verbose_name="active"
)

    created_at = models.DateTimeField(auto_now_add=True) 
    updated_at = models.DateTimeField(auto_now=True)     

    class Meta:
        db_table = 'buyers'
        verbose_name = 'buyer'
        verbose_name_plural = 'buyers'
        indexes = [
            models.Index(fields=['company']),
            models.Index(fields=['name']),
            models.Index(fields=['national_id']),
        ]
        ordering = ['-created_at']
        constraints = [
            models.UniqueConstraint(
                fields=['company', 'national_id'],
                name='unique_buyer_per_company',
                condition=models.Q(national_id__isnull=False)
            ),
        ]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if self.phone:
            self.phone = ''.join(filter(str.isdigit, self.phone))
        super().save(*args, **kwargs)