from fastapi import FastAPI
from app.routes.quickbooks import router as qb_router
from app.routes.customers import get_customers
from app.routes.vendors import get_vendors
from app.routes.invoices import get_invoices
from app.routes.ledger import get_ledger

app = FastAPI(title="ERP Migration API")
app.include_router(qb_router)


@app.get("/")
def home():
    return {"message": "ERP Migration Pipeline"}


@app.get("/customers")
def customers():
    return get_customers()


@app.get("/vendors")
def vendors():
    return get_vendors()


@app.get("/invoices")
def invoices():
    return get_invoices()


@app.get("/ledger")
def ledger():
    return get_ledger()