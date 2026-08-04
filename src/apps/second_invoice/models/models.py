# src/apps/second_invoice/models/models.py

from uuid import uuid4
from django.db import models
from django.core.validators import MinValueValidator


class SecondInvoice(models.Model):
    PAYMENT_METHOD_CHOICES = (
        ("cash", "Cash"),
        ("credit", "Credit"),
        ("mixed", "Mixed"),
    )

    STATUS_CHOICES = (
        ("draft", "Draft"),
        ("sent", "Sent"),
        ("accepted", "Accepted"),
        ("rejected", "Rejected"),
        ("cancelled", "Cancelled"),
    )

    id = models.UUIDField(
        primary_key=True,
        default=uuid4,
        editable=False
    )

    seller = models.ForeignKey(
        "companies.Company",
        on_delete=models.PROTECT,
        related_name="second_invoices"
    )

    buyer = models.ForeignKey(
        "buyers.Buyer",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="second_invoices"
    )

    invoice_number = models.CharField(
        max_length=100,
        unique=True
    )

    issue_datetime = models.DateTimeField()

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHOD_CHOICES
    )

    tax_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )

    tax_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)]
    )

    total_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )

    digital_signature = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="draft"
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "second_invoices"
        verbose_name = "second invoice"
        verbose_name_plural = "second invoices"
        ordering = ["-created_at"]

    def __str__(self):
        return self.invoice_number