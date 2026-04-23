from faker import Faker
import random

fake = Faker()

def generate_event():
    return {
        "user_id": random.randint(1000, 9999),
        "action": random.choice(["click", "view", "login"]),
        "device": random.choice(["mobile", "web"]),
        "location": fake.city()
    }
