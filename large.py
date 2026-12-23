numbers = [10, 25, 25, 8, 40, 40, 15]

largest = None
second_largest = None

for num in numbers:

    if num > largest if largest is not None else True:
        if num != largest:
            second_largest = largest
            largest = num

    elif num != largest:
        if second_largest is None or num > second_largest:
            second_largest = num

if second_largest is not None:
    print("Second Largest Unique Number:", second_largest)
else:
    print("Second largest unique number does not exist.")