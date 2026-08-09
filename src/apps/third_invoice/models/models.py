from uuid import uuid4

from django.db import models
from django.core.validators import MinValueValidator, RegexValidator


class ThirdInvoice(models.Model):
    """
    Third Type Invoice
    POS / Card Reader Invoice
    """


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
        related_name="third_invoices",
        verbose_name="seller company"
    )


    # POS terminal number
    terminal_number = models.CharField(
        max_length=50,
        verbose_name="terminal number"
    )


    # Unique invoice number
    invoice_number = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="invoice unique number"
    )


    # Transaction date and time
    transaction_datetime = models.DateTimeField(
        verbose_name="transaction datetime"
    )


    # Bank tracking code
    tracking_code = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="bank tracking code"
    )


    # Total transaction amount
    total_amount = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        validators=[
            MinValueValidator(0)
        ],
        verbose_name="total amount"
    )


    # Last four digits of buyer card
    buyer_card_last_four = models.CharField(
        max_length=4,
        validators=[
            RegexValidator(
                regex=r"^\d{4}$",
                message="Card last four digits must contain exactly 4 digits."
            )
        ],
        verbose_name="buyer card last four digits"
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

        db_table = "third_invoices"

        verbose_name = "third invoice"

        verbose_name_plural = "third invoices"

        ordering = [
            "-created_at"
        ]

        indexes = [
            models.Index(
                fields=["seller"]
            ),
            models.Index(
                fields=["status"]
            ),
            models.Index(
                fields=["transaction_datetime"]
            ),
        ]


    def __str__(self):
        return self.invoice_number