"""Object-ownership permissions for the public API views.

These are DRF permission classes (authorization), not authentication backends.
The configured authentication backend still identifies request.user; these
permissions then restrict each endpoint to records owned by that user.
"""

from django.db.models import Q
from django.core.exceptions import ValidationError
from rest_framework.exceptions import NotFound
from rest_framework.permissions import BasePermission

from src.apps.buyer.models.models import Buyer
from src.apps.company.models.models import Company
from src.apps.first_invoice.models.models import FirstInvoice
from src.apps.invoice_item.models.models import InvoiceItem
from src.apps.second_invoice.models.models import SecondInvoice
from src.apps.third_invoice.models.models import ThirdInvoice


class BaseOwnerPermission(BasePermission):
    """Base class for permissions that scope records to their creator."""

    detail_model = None
    detail_owner_lookup = None
    create_parent_fields = ()
    update_parent_fields = ()
    list_parent_fields = ()

    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False

        # Detail endpoints: hide both missing and foreign-owned records.
        object_id = view.kwargs.get("id")
        if object_id is not None:
            queryset = self.detail_model.objects.filter(
                pk=object_id,
                **{self.detail_owner_lookup: user},
            )
            if hasattr(self.detail_model, "is_active"):
                queryset = queryset.filter(is_active=True)
            if not queryset.exists():
                raise NotFound("Not found.")

        # Create endpoints: if a parent is supplied, it must belong to user.
        if request.method == "POST":
            self._check_parent_ownership(request.data, self.create_parent_fields, user)

        # A list endpoint that is scoped by a parent (e.g. buyers by company)
        # must verify that the requested parent belongs to the caller.
        if request.method == "GET" and object_id is None:
            self._check_parent_ownership(request.query_params, self.list_parent_fields, user)

        # If an API permits changing a parent relation, the new parent must
        # also belong to this user. (Most edit serializers make these fields read-only.)
        if request.method in ("PUT", "PATCH"):
            self._check_parent_ownership(request.data, self.update_parent_fields, user)

        return True

    @staticmethod
    def _check_parent_ownership(data, parent_fields, user):
        for field_name, model, owner_lookup in parent_fields:
            parent_id = data.get(field_name)
            # Missing values are left to serializer validation.
            if parent_id in (None, ""):
                continue
            try:
                queryset = model.objects.filter(pk=parent_id, **{owner_lookup: user})
                if hasattr(model, "is_active"):
                    queryset = queryset.filter(is_active=True)
                exists = queryset.exists()
            except (ValidationError, ValueError, TypeError):
                exists = False
            if not exists:
                raise NotFound("Related object not found.")


class IsCompanyOwner(BaseOwnerPermission):
    detail_model = Company
    detail_owner_lookup = "owner"


class IsBuyerOwner(BaseOwnerPermission):
    detail_model = Buyer
    detail_owner_lookup = "company__owner"
    create_parent_fields = (("company", Company, "owner"),)
    update_parent_fields = (("company", Company, "owner"),)
    list_parent_fields = (("company_id", Company, "owner"),)


class IsFirstInvoiceOwner(BaseOwnerPermission):
    detail_model = FirstInvoice
    detail_owner_lookup = "seller__owner"
    create_parent_fields = (("seller", Company, "owner"),)


class IsSecondInvoiceOwner(BaseOwnerPermission):
    detail_model = SecondInvoice
    detail_owner_lookup = "seller__owner"
    create_parent_fields = (("seller", Company, "owner"),)


class IsThirdInvoiceOwner(BaseOwnerPermission):
    detail_model = ThirdInvoice
    detail_owner_lookup = "seller__owner"
    create_parent_fields = (("seller", Company, "owner"),)


class IsInvoiceItemOwner(BaseOwnerPermission):
    detail_model = InvoiceItem

    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False

        item_id = view.kwargs.get("id")
        if item_id is not None:
            owned_item = InvoiceItem.objects.filter(pk=item_id).filter(
                Q(first_invoice__seller__owner=user, first_invoice__is_active=True)
                | Q(second_invoice__seller__owner=user, second_invoice__is_active=True)
            ).exists()
            if not owned_item:
                raise NotFound("Not found.")

        if request.method == "POST":
            # The serializer validates that exactly one parent is provided.
            self._check_invoice_parent(request.data, user)

        return True

    @staticmethod
    def _check_invoice_parent(data, user):
        parent_values = (
            (data.get("first_invoice"), FirstInvoice),
            (data.get("second_invoice"), SecondInvoice),
        )
        for parent_id, model in parent_values:
            if parent_id in (None, ""):
                continue
            try:
                exists = model.objects.filter(
                    pk=parent_id,
                    seller__owner=user,
                    is_active=True,
                ).exists()
            except (ValidationError, ValueError, TypeError):
                exists = False
            if not exists:
                raise NotFound("Related invoice not found.")
