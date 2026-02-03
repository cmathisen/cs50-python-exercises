import re

def main():
    while True:
        date = get_date()
        try:
            month, day, year = parse_date(date)
            validate_date(month, day, year)
            break
        except ValueError:
            continue

    # Continue on with the parsed date
    converted_date = convert_date(month, day, year)
    print(converted_date)

def get_date():
    return input('Date: ').strip()

def parse_date(date):
    if len(date) == 0:
        raise ValueError()
    elif re.fullmatch(r"[0-9]{1,2}\/[0-9]{1,2}\/[0-9]{4}", date):
        month, day, year = date.split('/')
        month = int(month)
        day = int(day)
        year = int(year)
    elif re.fullmatch(r"[a-zA-Z]+\s[0-9]{1,2}\,\s[0-9]{4}", date):
        month, day, year = date.split(' ')
        if month not in get_months():
            raise ValueError()
        month = get_months().index(month) + 1
        day = int(day.replace(',', ''))
        year = int(year)
    else:
        raise ValueError()
    return month, day, year

def validate_date(month, day, year):
    # Validate month
    if month < 1 or month > 12:
        raise ValueError()
    # Validate day
    if day < 1 or day > 31:
        raise ValueError()
    # Validate year
    if year < 1:
        raise ValueError()

def convert_date(month, day, year):
    return f"{year}-{month:02}-{day:02}"

def get_months():
    return [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December"
    ]

main()
