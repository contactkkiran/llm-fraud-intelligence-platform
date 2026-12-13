from fastapi import FastAPI
from backend.schemas.transaction import TransactionRequest

app = FastAPI(
    title="Grade LLM Fraud Intelligence Platform",
    description="Enterprise AI-powered Fraud Investigation Platform",
    version="1.0.0",
)


@app.get("/")
async def root():
    return {"application": "Grade LLM Fraud Intelligence Platform", "status": "running"}


@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "fraud-intelligence-api"}


@app.post("/api/v1/transactions")
async def receive_transaction(transaction: TransactionRequest):
    return {
        "status": "received",
        "transaction_id": transaction.transaction_id,
        "customer_id": transaction.customer_id,
        "amount": transaction.amount,
        "currency": transaction.currency,
        "message": "Transaction received for fraud assessment",
    }
