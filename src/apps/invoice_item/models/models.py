from django.db import models
from uuid import uuid4
from django.core.validators import MinValueValidator


class InvoiceItem(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid4,
        editable=False
    )

    first_invoice = models.ForeignKey(
        "first_invoice.FirstInvoice",
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name="items"
    )

    second_invoice = models.ForeignKey(
        "second_invoice.SecondInvoice",
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name="items"
    )

    description = models.CharField(
        max_length=255,
        verbose_name="description"
    )

    quantity = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name="quantity"
    )

    unit = models.CharField(
        max_length=50,
        null=True,
        blank=True,
        verbose_name="unit"
    )

    unit_price = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name="unit price"
    )

    total_price = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name="total price"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "invoice_items"
        verbose_name = "invoice item"
        verbose_name_plural = "invoice items"

    def __str__(self):
        return self.description