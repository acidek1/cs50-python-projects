list = [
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
    "December",
]


def main():
    while True:
        date = input("Date: ")
        try:
            date1 = convert_words(date)
            print(date1)
            break
        except ValueError:
            try:
                date1 = convert_numbers(date)
                print(date1)
                break
            except ValueError:
                print("Date is invalid.")
        except (UnboundLocalError, TypeError):
            print("Date is invalid.")


def convert_numbers(date):
    month, day, year = date.split("/")
    if int(month) > 12 or int(month) < 1:
        raise ValueError("Invalid month")
    month, day, year = convert(month, day, year)
    date = f"{year}-{day}-{month}"
    return date


def convert_words(date):
    month, day, year = date.split(" ")
    if "," in day:
        day = day.replace(",", "")
    else:
        raise ValueError("Date is invalid")
    month = month.title()
    month_index = list.index(month) + 1
    month_index, day, year = convert(month_index, day, year)
    date = f"{year}-{day}-{month_index}"
    return date


def convert(day, month, year):
    day = int(day)
    year = int(year)
    month = int(month)
    if day > 31 or day <= 0:
        raise ValueError("Date is invalid.")
    if month > 12 or month <= 0:
        raise ValueError("Date is invalid.")
    day = f"{day:02d}"
    month = f"{month:02d}"
    year = f"{year:04d}"

    return month, day, year


main()
