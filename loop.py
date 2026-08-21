# st = 15
# end = 27
# while st <= end:
#     print(st, "Hello World")
#     st += 1
# '''
# * 
# * * 
# * * * 
# * * * * 
# * * * * * 
# '''

# st = 1
# line = int(input("Enter line no: "))

# while st <= line:
#     print("* " * st)

#     st += 1

#  11 -> 0
# st = 11
# while(st >= 0):
#     print("Hello")
#     st -= 1 # st = st + 1

# for loop
#  range(15) -> 0 -> 14
#  range(1, 15) -> 1 -> 14
#  range(1, 15, 3) -> 1, 4, 7, 10, 13
# for i in range(1, 15, 3):
#     print(i)


# for num in range(1, 13):
#     print(num, "th Month", num, "th Month")
#     print(f"{num} th Month {num} st Month")


# name = "Ramu"
# age = 14
# address = "Kolkata"
# salary = 10000
# print("Hello, My name is", name, "My age is: ", age, "I am from ", address, " My salary is: ", salary)
# # formated string
# print(f"Hello, My name is {name} My age is {age} Iam from {address} My salary is {salary}")

# nested loop ☠️

# for month in range(1, 13): # month
#     for days in range(1, 31):
#         print(f"{days}th day of {month} Month")

# for i in range(1, 6):
#     for j in range(1, i+1):
#         print(i, end='')
#     print()

# for i in range(1, 6):
#     for j in range(1, i+1):
#         print(j, end='')
#     print()


# line = 5
# star = 1
# for i in range(1, 6):
#     #  gap
#     for j in range(1, line+1):
#         print("  ", end='')
#     # star
#     for j in range(1, star+1):
#         print("* ", end='')
#     print()
#     line -= 1
#     star += 2



# for i in range(1, 6):
#     for j in range(1, 6):
#         print(j, end=' ')

#     print()
    

# 1. Square Hollow Pattern

# Output:

# * * * * *
# *       *
# *       *
# *       *
# * * * * *



# n = 5

# for i in range(n):
#     for j in range(n):
#         if i == 0 or i == n - 1 or j == 0 or j == n - 1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()



# 2. Number Triangle

# Output:

# 1
# 2 2
# 3 3 3
# 4 4 4 4



# n = 4

# for i in range(1, n + 1):
#     for j in range(i):
#         print(i, end=" ")
#     print()




# 3. Number Increasing Pyramid

# Output:

# 1
# 1 2
# 1 2 3
# 1 2 3 4



# n = 4

# for i in range(1, n + 1):
#     for j in range(1, i + 1):
#         print(j, end=" ")
#     print()



# 4. Number Increasing Reverse Pyramid

# Output:

# 1 2 3 4
# 1 2 3
# 1 2
# 1



# n = 4

# for i in range(n, 0, -1):
#     for j in range(1, i + 1):
#         print(j, end=" ")
#     print()




# 5. Number Changing Pyramid

# Output:

# 1
# 2 3
# 4 5 6
# 7 8 9 10



# n = 4
# num = 1

# for i in range(1, n + 1):
#     for j in range(i):
#         print(num, end=" ")
#         num += 1
#     print()



# 6. Zero-One Triangle

# Output:

# 1
# 0 1
# 1 0 1
# 0 1 0 1



# n = 4

# for i in range(1, n + 1):
#     for j in range(i):
#         if (i + j) % 2 == 0:
#             print(1, end=" ")
#         else:
#             print(0, end=" ")
#     print()



# 7. Palindrome Triangle

# Output:

# 1
# 2 1 2
# 3 2 1 2 3
# 4 3 2 1 2 3 4



# n = 4

# for i in range(1, n + 1):

#     for j in range(i, 0, -1):
#         print(j, end=" ")

#     for j in range(2, i + 1):
#         print(j, end=" ")

#     print()



# 8. Rhombus Pattern

# Output:

# * * * *
# * * * *
# * * * *
# * * * *



# n = 4

# for i in range(n):
#     for j in range(n):
#         print("*", end=" ")
#     print()

# If you want a slanted rhombus:

# n = 4

# for i in range(n):
#     print(" " * i, end="")
#     for j in range(n):
#         print("*", end=" ")
#     print()



# 9. Diamond Pattern

# Output:

#    *
#   * *
#  * * *
# * * * *
#  * * *
#   * *
#    *



# n = 4

# # Upper half
# for i in range(1, n + 1):
#     print(" " * (n - i), end="")

#     for j in range(i):
#         print("*", end=" ")

#     print()

# # Lower half
# for i in range(n - 1, 0, -1):
#     print(" " * (n - i), end="")

#     for j in range(i):
#         print("*", end=" ")

#     print()



# 10. Butterfly Star Pattern

# Output:

# *       *
# * *   * *
# * * * * *
# * *   * *
# *       *



# n = 4

# for i in range(1, n + 1):

#     for j in range(i):
#         print("*", end=" ")

#     for j in range(2 * (n - i)):
#         print(" ", end=" ")

#     for j in range(i):
#         print("*", end=" ")

#     print()

# for i in range(n - 1, 0, -1):

#     for j in range(i):
#         print("*", end=" ")

#     for j in range(2 * (n - i)):
#         print(" ", end=" ")

#     for j in range(i):
#         print("*", end=" ")

#     print()



# 11. Square Fill Pattern

# Output:

# * * * * * *
# * * * * * *
# * * * * * *
# * * * * * *
# * * * * * *
# * * * * * *



# n = 6

# for i in range(n):
#     for j in range(n):
#         print("*", end=" ")
#     print()



# 12. Right Half Pyramid

# Output:

# *
# * *
# * * *
# * * * *
# * * * * *



# n = 5

# for i in range(1, n + 1):
#     for j in range(i):
#         print("*", end=" ")
#     print()


# 13. Reverse Right Half Pyramid

# Output:

# * * * * *
# * * * *
# * * *
# * *
# *



# n = 5

# for i in range(n, 0, -1):
#     for j in range(i):
#         print("*", end=" ")
#     print()



# 14. Left Half Pyramid

# Output:

#         *
#       * *
#     * * *
#   * * * *
# * * * * *



# n = 5

# for i in range(1, n + 1):

#     for j in range(n - i):
#         print(" ", end=" ")

#     for j in range(i):
#         print("*", end=" ")

#     print()



# 15. Reverse Left Half Pyramid

# Output:

# * * * * *
#   * * * *
#     * * *
#       * *
#         *



# n = 5

# for i in range(n, 0, -1):

#     for j in range(n - i):
#         print(" ", end=" ")

#     for j in range(i):
#         print("*", end=" ")

#     print()



# 16. K Pattern

# Output:

# * * * *
# * *
# *
# * *
# * * * *



# n = 5

# for i in range(n):
#     if i <= n // 2:
#         stars = n - i
#     else:
#         stars = i + 1

#     for j in range(stars):
#         print("*", end=" ")

#     print()


# 17. Triangle Star Pattern

# Output:

#     *
#    * *
#   * * *
#  * * * *
# * * * * *



# n = 5

# for i in range(1, n + 1):

#     for j in range(n - i):
#         print(" ", end=" ")

#     for j in range(i):
#         print("*", end=" ")

#     print()


# 18. Reverse Number Triangle Pattern

# Output:

# 1 2 3 4
#   2 3 4
#     3 4
#       4

# n = 4

# for i in range(1, n + 1):

#     for j in range(i - 1):
#         print(" ", end="  ")

#     for j in range(i, n + 1):
#         print(j, end=" ")

#     print()


# 19. Mirror Image Triangle Pattern

# Output:

# 1 2 3 4
#   2 3 4
#     3 4
#       4

# n = 4

# for i in range(1, n + 1):

#     print(" " * (i - 1), end="")

#     for j in range(i, n + 1):
#         print(j, end=" ")

#     print()


# 20. Hollow Triangle Pattern

# Output:

#     *
#    * *
#   *   *
#  *     *
# *********

# n = 5

# for i in range(1, n + 1):

#     for j in range(n - i):
#         print(" ", end=" ")

#     for j in range(1, 2 * i):

#         if j == 1 or j == 2 * i - 1 or i == n:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")

#     print()


# 21. Hollow Reverse Triangle Pattern

# Output:

# * * * * *
#  *     *
#   *   *
#    * *
#     *

# n = 5

# for i in range(n, 0, -1):

#     for j in range(n - i):
#         print(" ", end=" ")

#     for j in range(1, 2 * i):

#         if i == n or j == 1 or j == 2 * i - 1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")

#     print()


# 22. Hollow Diamond Pyramid

# Output:

#     *
#    * *
#   *   *
#  *     *
# *       *
#  *     *
#   *   *
#    * *
#     *

# n = 5

# # Upper half
# for i in range(1, n + 1):

#     print(" " * (n - i), end="")

#     for j in range(1, 2 * i):

#         if j == 1 or j == 2 * i - 1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")

#     print()

# # Lower half
# for i in range(n - 1, 0, -1):

#     print(" " * (n - i), end="")

#     for j in range(1, 2 * i):

#         if j == 1 or j == 2 * i - 1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")

#     print()


# 23. Hollow Hourglass Pattern

# Output:

# *       *
#  *     *
#   *   *
#    * *
#     *
#    * *
#   *   *
#  *     *
# *       *

# n = 5

# # Upper
# for i in range(n, 0, -1):

#     print(" " * (n - i), end="")

#     for j in range(1, 2 * i):

#         if j == 1 or j == 2 * i - 1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")

#     print()

# # Lower
# for i in range(2, n + 1):

#     print(" " * (n - i), end="")

#     for j in range(1, 2 * i):

#         if j == 1 or j == 2 * i - 1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")

#     print()


# 24. Pascal's Triangle

# Output:

#        1
#       1 1
#      1 2 1
#     1 3 3 1

# n = 4

# for i in range(n):

#     # Spaces
#     for j in range(n - i):
#         print(" ", end=" ")

#     value = 1

#     for j in range(i + 1):

#         print(value, end=" ")

#         value = value * (i - j) // (j + 1)

#     print()


# 25. Right Pascal's Triangle

# Output:

# *
# * *
# * * *
# * *
# *

# n = 3

# for i in range(1, n + 1):

#     for j in range(i):
#         print("*", end=" ")

#     print()

# for i in range(n - 1, 0, -1):

#     for j in range(i):
#         print("*", end=" ")

#     print()
