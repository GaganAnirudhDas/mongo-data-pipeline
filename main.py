import time
from datetime import datetime, UTC
from db import collection
from api import get_crypto_price
from generator import generate_event

for _ in range(10):
    api_data = get_crypto_price()
    event = generate_event()

    document = {
        **event,
        "api_data": api_data,
        "timestamp": datetime.now(UTC)
    }

    collection.insert_one(document)

    print("Inserted:", document)

    time.sleep(2)