"""
freeCodeCamp Daily Coding Challenge (26.11.2026)

Question: BuzzFizz
- Given an array, determine if it is a correct FizzBuzz sequence from 1 to the
  last item in the array. A sequence is correct if:

- Numbers that are multiples of 3 are replaced with "Fizz"
- Numbers that are multiples of 5 are replaced with "Buzz"
- Numbers that are multiples of both 3 and 5 are replaced with "FizzBuzz"
- All other numbers remain as integers in ascending order, starting from 1.
- The array must start at 1 and have no missing or extra elements.
"""


def is_fizz_buzz(sequence):
    # Return False when empty user input
    if not sequence:
        return False

    # Check each item in the sequence (user input)
    # Loop starts from number 1 to len(sequence)
    for number in range(1, len(sequence) + 1):
        # variable item to access element in each index
        # use number - 1 as index starts at 0
        item = sequence[number - 1]

        # Check numbers that are multiple of 3 and 5 is replaced by FizzBuzz
        if number % 3 == 0 and number % 5 == 0:
            if item != "FizzBuzz":
                return False

        # Check numbers that are multiple of 3 is replaced by Fizz
        elif number % 3 == 0:
            if item != "Fizz":
                return False

        # Check numbers that are multiple of 5 is replaced by Buzz
        elif number % 5 == 0:
            if item != "Buzz":
                return False

        # Check for ascending order input
        # Example: Number at position 4 need to be 4
        #          if item is not 4, return False
        else:
            if item != number:
                return False

    return True


print(is_fizz_buzz([1, 2, "Fizz", 4]))
