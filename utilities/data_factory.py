"""Unique employee data so every run creates its own records."""
import random

from faker import Faker

fake = Faker("en_IN")


def new_employee() -> dict:
    return {
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        # OrangeHRM allows up to 10 characters for Employee Id
        "employee_id": f"QA{random.randint(10_000_000, 99_999_999)}",
    }
