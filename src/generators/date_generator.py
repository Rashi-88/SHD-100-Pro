import random
from datetime import datetime, timedelta


def generate_admission_date() -> datetime:
    """
    Generate a random admission date within the last year.
    """
    today = datetime.today()
    days_ago = random.randint(1, 365)

    return today - timedelta(days=days_ago)


def generate_discharge_date(admission_date: datetime) -> datetime:
    """
    Generate a discharge date after admission.
    """
    length_of_stay = random.randint(2, 10)

    return admission_date + timedelta(days=length_of_stay)