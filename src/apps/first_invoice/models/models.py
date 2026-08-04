# first_invoice/models.py

from uuid import uuid4

from django.db import models
from django.core.validators import MinValueValidator


class FirstInvoice(models.Model):
    """
    First Type Invoice
    Complete electronic invoice
    """

    PAYMENT_METHODS = (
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

    # Primary Key
    id = models.UUIDField(
        primary_key=True,
        default=uuid4,
        editable=False
    )

    # Seller company
    seller = models.ForeignKey(
        "companies.Company",
        on_delete=models.PROTECT,
        related_name="first_invoices",
        verbose_name="seller company"
    )

    # Buyer
    buyer = models.ForeignKey(
        "buyers.Buyer",
        on_delete=models.PROTECT,
        related_name="first_invoices",
        verbose_name="buyer"
    )

    # Invoice unique number
    invoice_number = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="invoice unique number"
    )

    # Invoice creation date
    issue_datetime = models.DateTimeField(
        verbose_name="issue datetime"
    )

    # Payment method
    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHODS,
        verbose_name="payment method"
    )

    # Cash payment amount
    cash_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0,
        validators=[
            MinValueValidator(0)
        ],
        verbose_name="cash amount"
    )

    # Credit payment amount
    credit_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0,
        validators=[
            MinValueValidator(0)
        ],
        verbose_name="credit amount"
    )

    # Tax percentage
    tax_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        verbose_name="tax rate"
    )

    # Tax amount
    tax_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0,
        validators=[
            MinValueValidator(0)
        ],
        verbose_name="tax amount"
    )

    # Additional charges
    toll_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0,
        validators=[
            MinValueValidator(0)
        ],
        verbose_name="toll amount"
    )

    # Total invoice amount
    total_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        validators=[
            MinValueValidator(0)
        ],
        verbose_name="total amount"
    )

    # Digital signature
    digital_signature = models.TextField(
        verbose_name="digital signature"
    )

    # Invoice status
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="draft",
        verbose_name="invoice status"
    )

    # Soft delete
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

        db_table = "first_invoices"

        verbose_name = "first invoice"

        verbose_name_plural = "first invoices"

        ordering = [
            "-created_at"
        ]

        indexes = [
            models.Index(
                fields=["seller"]
            ),
            models.Index(
                fields=["buyer"]
            ),
            models.Index(
                fields=["status"]
            ),
            models.Index(
                fields=["issue_datetime"]
            ),
        ]


    def __str__(self):
        return self.invoice_number