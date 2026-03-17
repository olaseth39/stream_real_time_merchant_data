from fastapi import FastAPI
from sse_starlette.sse import EventSourceResponse
from faker import Faker
import random, uuid, asyncio
from datetime import datetime

app = FastAPI()
faker = Faker()

async def transaction_stream():
    while True:
        transaction = {
            "TransactionID": str(uuid.uuid4()),
            "customer_id": str(uuid.uuid4()),
            "AccountNumber": faker.iban(),
            "account_id": str(uuid.uuid4()),
            "merchant_id": str(uuid.uuid4()),
            "device_id": str(uuid.uuid4()),
            "ip_address": faker.ipv4(),
            "geo_location": faker.city(),
            "channel": random.choice(["Online", "Mobile", "ATM", "Branch"]),
            "CustomerName": faker.name(),
            "TransactionType": random.choice(["Deposit", "Withdrawal", "Transfer", "Payment"]),
            "Amount": round(random.uniform(10, 10000), 2),
            "Currency": random.choice(["USD", "EUR", "NGN"]),
            "Timestamp": datetime.now().isoformat(),
            "MerchantName": faker.company(),
            "Status": random.choice(["Success", "Pending", "Failed"]),
            "session_id": str(uuid.uuid4()),
            "autentication_method": random.choice(["Password", "Biometric", "OTP"])
        }
        # Yield transaction as JSON string
        yield {"event": "transaction", "data": str(transaction)}
        await asyncio.sleep(1)  # send every second

@app.get("/stream-transactions")
async def stream_transactions():
    return EventSourceResponse(transaction_stream())
