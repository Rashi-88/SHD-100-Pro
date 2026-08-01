import random
from faker import Faker

fake = Faker()


def generate_gender() -> str:
    return random.choice(["Male", "Female"])


def generate_first_name(gender: str) -> str:
    if gender == "Male":
        return fake.first_name_male()
    return fake.first_name_female()


def generate_last_name() -> str:
    return fake.last_name()


def generate_age() -> int:
    return random.randint(30, 90)