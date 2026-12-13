from pydantic import BaseModel, Field
from typing import Literal


class TransactionRequest(BaseModel):

    transaction_id: str = Field(min_length=5, max_length=50)

    customer_id: str = Field(min_length=5, max_length=50)

    amount: float = Field(gt=0, le=100000000)

    currency: Literal["INR", "USD", "EUR"]

    location: str

    transaction_type: Literal[
        "DOMESTIC_TRANSFER", "INTERNATIONAL_TRANSFER", "CARD_PAYMENT", "ATM_WITHDRAWAL"
    ]

    channel: Literal["MOBILE_BANKING", "INTERNET_BANKING", "ATM", "BRANCH"]
