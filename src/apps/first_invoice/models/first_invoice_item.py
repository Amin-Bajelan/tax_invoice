from django.db import models
from uuid import uuid4
from src.apps.first_invoice.models.models import FirstInvoice
from django.core.validators import MinValueValidator

class FirstInvoiceItem(models.Model):
    """
    Products or services inside first type invoice
    """


    id = models.UUIDField(
        primary_key=True,
        default=uuid4,
        editable=False
    )


    invoice = models.ForeignKey(
        FirstInvoice,
        on_delete=models.CASCADE,
        related_name="items",
        verbose_name="invoice"
    )


    description = models.CharField(
        max_length=255,
        verbose_name="product/service description"
    )


    quantity = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[
            MinValueValidator(0)
        ],
        verbose_name="quantity"
    )


    unit = models.CharField(
        max_length=50,
        verbose_name="measurement unit"
    )


    unit_price = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        validators=[
            MinValueValidator(0)
        ],
        verbose_name="unit price"
    )


    total_price = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        validators=[
            MinValueValidator(0)
        ],
        verbose_name="row total price"
    )


    created_at = models.DateTimeField(
        auto_now_add=True
    )


    updated_at = models.DateTimeField(
        auto_now=True
    )


    class Meta:

        db_table = "first_invoice_items"

        verbose_name = "first invoice item"

        verbose_name_plural = "first invoice items"


    def __str__(self):
        return self.description