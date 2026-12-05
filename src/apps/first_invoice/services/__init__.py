from src.apps.first_invoice.services.get_first_invoice import (
    get_first_invoice_by_id_service,
    get_list_first_invoice_by_user_id_service,
)
from src.apps.first_invoice.services.delete_first_invoice import delete_first_invoice_service
from src.apps.first_invoice.services.create_first_invoice import create_first_invoice_service
from src.apps.first_invoice.services.update_first_invoice import update_first_invoice_service
# Backwards-compatible name used by API views.
update_first_invoice = update_first_invoice_service
