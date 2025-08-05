import time

def get_age():
    current_year = time.localtime().tm_year
    current_month = time.localtime().tm_mon
    birth_year = 2005
    birth_month = 10  # October
    age = current_year - birth_year
    if current_month < birth_month:
        age -= 1
    return age
