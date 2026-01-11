import random
import string

def random_email_valid():
    random_part = ''.join(random.choices(string.ascii_lowercase, k=7))
    email = f"test_{random_part}@lalala.ru"
    return email

def random_email_invalid():
    random_part = ''.join(random.choices(string.ascii_lowercase, k=7))
    email = f"test_{random_part}.ru"
    return email