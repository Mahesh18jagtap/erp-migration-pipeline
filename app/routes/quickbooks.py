from fastapi import APIRouter

router = APIRouter()

loaded_invoices = []

@router.post("/quickbooks/invoices")
def load_invoice(invoice: dict):
    loaded_invoices.append(invoice)

    return {
        "status": "success",
        "invoice_loaded": invoice
    }


@router.get("/quickbooks/invoices")
def get_loaded_invoices():
    return loaded_invoices