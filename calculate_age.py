"""
freeCodeCamp Daily Coding Challenge (27.11.2026)

Question: What's My Age Again?
- Given the date of someone's birthday in the format YYYY-MM-DD, return the
  person's age as of November 27th, 2025.

- Assume all birthdays are valid dates before November 27th, 2025.
- Return the age as an integer.
- Be sure to account for whether the person has already had their birthday
  in 2025.
"""


def calculate_age(birthday):
    # List comprehension to split user input by - to get YYYY, MM, DD
    parts = [int(i) for i in birthday.split("-")]
    age = 0

    # Access each part of the list
    # parts[0] = Year, parts[1] = Month parts[2] = Day
    if parts[0] <= 2025:
        age = 2025 - parts[0]

        # age -= 1 when Month > 11, means they haven't had their birthday
        # if Month = 11 but Day > 27, means they haven't had their birthday,
        # so age -= 1
        if parts[1] > 11 or (parts[1] == 11 and parts[2] > 27):
            age -= 1

    else:
        print("Invalid dates, please insert date before November 27th, 2025")

    return age


print(calculate_age("2000-11-20"))
