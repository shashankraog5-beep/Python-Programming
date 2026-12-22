# Number Analysis Program

num = int(input("Enter an integer: "))

# 1. Even or Odd
if num % 2 == 0:
    print("The number is Even")
else:
    print("The number is Odd")

# 2. Prime Number Check
if num > 1:
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            print("The number is not Prime")
            break
    else:
        print("The number is Prime")
else:
    print("The number is not Prime")

# 3. Reverse of Number
reverse = int(str(abs(num))[::-1])

if num < 0:
    reverse = -reverse

print("Reverse of number:", reverse)

# 4. Sum of Digits
digit_sum = sum(int(digit) for digit in str(abs(num)))

print("Sum of digits:", digit_sum)

# 5. Palindrome Check
if str(abs(num)) == str(abs(num))[::-1]:
    print("The number is a Palindrome")
else:
    print("The number is not a Palindrome")