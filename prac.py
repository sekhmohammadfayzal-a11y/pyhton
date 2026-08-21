number = int(input("Enter your number: "))
# import math

# # Using built-in module
# print(math.factorial(5)) # Output: 120

# # Or using a loop
# def factorial(n):
#     result = 1
#     for i in range(1, n + 1):
#         result *= i
#     return result

# print(factorial(5)) # Output: 120
factorial = 1
i = 1

while i <= number:
    factorial *= i
    i += 1  # Increment i

print(f"The factorial of {number} is {factorial}")