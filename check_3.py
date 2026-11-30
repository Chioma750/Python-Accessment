# Find the second-largest distinct number.
# Return None if there isn't a second-largest distinct number.

def second_largest_number(numbers):
    largest = None
    second_largest = None

    for num in numbers:
        if largest is None or num > largest:
            second_largest = largest
            largest = num
            
        elif num != largest and (second_largest is None or num > second_largest):
            second_largest = num
    return second_largest

print(second_largest_number([10, 5, 20, 8, 15]))
