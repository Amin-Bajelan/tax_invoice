"""Ownership helpers for the invoice API.

All detail endpoints deliberately return 404 for objects owned by another user,
so the API does not disclose whether another user's identifiers exist.
"""
from django.db.models import Q
from django.core.exceptions import ValidationError
from src.apps.company.models.models import Company
from src.apps.first_invoice.models.models import FirstInvoice
from src.apps.second_invoice.models.models import SecondInvoice
from src.apps.third_invoice.models.models import ThirdInvoice
from src.apps.invoice_item.models.models import InvoiceItem


def user_owns_company(user, company_id):
    try:
        return Company.objects.filter(pk=company_id, owner_id=user.pk, is_active=True).exists()
    except (ValueError, ValidationError, TypeError):
        return False


def user_owns_invoice(user, invoice_model, invoice_id):
    try:
        return invoice_model.objects.filter(pk=invoice_id, seller__owner_id=user.pk, is_active=True).exists()
    except (ValueError, ValidationError, TypeError):
        return False


def user_owns_object(user, resource, object_id):
    if not user or not user.is_authenticated:
        return False
    if resource == "company":
        return user_owns_company(user, object_id)
    models = {
        "first_invoice": FirstInvoice,
        "second_invoice": SecondInvoice,
        "third_invoice": ThirdInvoice,
    }
    if resource in models:
        return user_owns_invoice(user, models[resource], object_id)
    if resource == "invoice_item":
        try:
            return InvoiceItem.objects.filter(pk=object_id).filter(
                Q(first_invoice__seller__owner_id=user.pk, first_invoice__is_active=True) |
                Q(second_invoice__seller__owner_id=user.pk, second_invoice__is_active=True)
            ).exists()
        except (ValueError, ValidationError, TypeError):
            return False
    return False


def user_owns_invoice_parent(user, *, first_invoice_id=None, second_invoice_id=None):
    # An item must reference exactly one invoice, and that invoice must belong to user.
    if bool(first_invoice_id) == bool(second_invoice_id):
        return False
    if first_invoice_id:
        return user_owns_invoice(user, FirstInvoice, first_invoice_id)
    return user_owns_invoice(user, SecondInvoice, second_invoice_id)
