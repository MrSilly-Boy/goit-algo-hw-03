import random


def get_numbers_ticket(min, max, quantity):
    """
    Generate a sorted list of unique random lottery numbers.

    Args:
        min (int): Minimum possible number in the set, at least 1.
        max (int): Maximum possible number in the set, at most 1000.
        quantity (int): Amount of unique numbers to choose.

    Returns:
        list[int]: Sorted list of unique random numbers.
        Returns an empty list if the input parameters are invalid.
    """
    if not all(isinstance(value, int) for value in (min, max, quantity)):
        return []

    elif min < 1 or max > 1000 or min > max:
        return []

    available_numbers = max - min + 1
    if quantity < 1 or quantity > available_numbers:
        return []

    return sorted(random.sample(range(min, max + 1), quantity))


lottery_numbers = get_numbers_ticket(1, 49, 6)
print("Ваші лотерейні числа:", lottery_numbers)