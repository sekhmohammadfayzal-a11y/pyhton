# # 1. ATM Withdrawal System

# balance = float(input("Enter your balance: "))
# withdrawal = float(input("Enter withdrawal amount: "))

# if balance >= withdrawal:
#     if balance - withdrawal >= 1000:
#         if withdrawal % 100 == 0:
#             balance = balance - withdrawal
#             print("Withdrawal successful")
#             print("Remaining balance:", balance)
#         else:
#             print("Withdrawal must be a multiple of 100")
#     else:
#         print("You must maintain a minimum balance of $1000")
# else:
#     print("Insufficient balance")



# 2. Scholarship Eligibility

# marks = float(input("Enter your marks: "))
# attendance = float(input("Enter attendance percentage: "))
# income = float(input("Enter family income: "))

# if marks >= 90:
#     if attendance >= 85:
#         if income < 300000:
#             print("Full Scholarship")
#         else:
#             print("50% Scholarship")
#     else:
#         print("Not Eligible: Attendance is too low")

# elif marks >= 80:
#     if attendance >= 90:
#         if income < 200000:
#             print("25% Scholarship")
#         else:
#             print("Not Eligible: Income is too high")
#     else:
#         print("Not Eligible: Attendance is too low")

# else:
#     print("Not Eligible: Marks are too low")





# 3. Loan Approval

# salary = float(input("Enter salary: "))
# credit_score = int(input("Enter credit score: "))
# existing_loan = input("Do you have an existing loan? (yes/no): ").lower()
# age = int(input("Enter age: "))

# if salary >= 50000:
#     if credit_score >= 750:
#         if existing_loan == "no":
#             if 21 <= age <= 60:
#                 print("Loan Approved")
#             else:
#                 print("Rejected: Age must be between 21 and 60")
#         else:
#             print("Rejected: Existing loan found")
#     else:
#         print("Rejected: Credit score is too low")
# else:
#     print("Rejected: Salary is too low")




# 4. Hospital Emergency Priority

# age = int(input("Enter age: "))
# heart_rate = int(input("Enter heart rate: "))
# oxygen = int(input("Enter oxygen level: "))
# temperature = float(input("Enter temperature: "))

# if oxygen < 90:
#     if heart_rate > 120:
#         print("ICU")
#     else:
#         print("Emergency Ward")

# elif oxygen <= 95:
#     if temperature > 102:
#         print("Observation")
#     else:
#         print("Normal Ward")

# else:
#     print("Normal Ward")




# 5. Online Shopping Discount

# amount = float(input("Enter shopping amount: "))
# premium = input("Are you a premium member? (yes/no): ").lower()
# coupon = input("Do you have a coupon? (yes/no): ").lower()

# if amount > 10000:
#     if premium == "yes":
#         if coupon == "yes":
#             discount = 30
#         else:
#             discount = 20
#     else:
#         discount = 10

# elif amount > 5000:
#     if premium == "yes":
#         discount = 15
#     else:
#         discount = 5

# else:
#     discount = 0

# print("Discount:", discount, "%")




# 6. Password Validation

# password = input("Enter password: ")

# if len(password) >= 8:
#     if any(char.isupper() for char in password):
#         if any(char.islower() for char in password):
#             if any(char.isdigit() for char in password):
#                 if any(not char.isalnum() for char in password):
#                     print("Strong Password")
#                 else:
#                     print("Password needs a special character")
#             else:
#                 print("Password needs a digit")
#         else:
#             print("Password needs a lowercase letter")
#     else:
#         print("Password needs an uppercase letter")
# else:
#     print("Password must contain at least 8 characters")




# 7. College Admission

# pcm = float(input("Enter PCM average: "))
# jee_rank = int(input("Enter JEE rank: "))
# sports = input("Do you have a national-level sports certificate? (yes/no): ").lower()

# if sports == "yes":
#     print("Direct Admission")

# elif pcm >= 90:
#     if jee_rank < 5000:
#         print("Admission in CSE")

# elif pcm >= 85:
#     if jee_rank < 15000:
#         print("Admission in IT")

# else:
#     print("Admission Rejected")




# 8. Employee Bonus

# experience = int(input("Enter years of experience: "))
# rating = float(input("Enter rating: "))
# salary = float(input("Enter salary: "))

# if experience > 10:
#     if rating >= 4.5:
#         bonus = salary * 25 / 100
#         print("Bonus:", bonus)
#     else:
#         print("No Bonus")

# elif experience > 5:
#     if rating >= 4:
#         bonus = salary * 15 / 100
#         print("Bonus:", bonus)
#     else:
#         print("No Bonus")

# elif experience > 2:
#     if rating >= 3:
#         bonus = salary * 8 / 100
#         print("Bonus:", bonus)
#     else:
#         print("No Bonus")

# else:
#     print("No Bonus")




# 9. Smart Traffic Signal

# ambulance = input("Is ambulance present? (yes/no): ").lower()
# vehicles = int(input("Enter vehicle count: "))
# rain = input("Is it raining? (yes/no): ").lower()

# if ambulance == "yes":
#     print("Green Immediately")

# else:
#     if vehicles > 100:
#         if rain == "yes":
#             print("Green for 90 seconds")
#         else:
#             print("Green for 60 seconds")
#     else:
#         print("Normal Timing")



        
# 10. Flight Check-in

# passport = input("Is passport valid? (yes/no): ").lower()
# visa = input("Is visa valid? (yes/no): ").lower()
# baggage = float(input("Enter baggage weight: "))
# hours = float(input("Hours before departure: "))

# if passport == "yes":
#     if visa == "yes":
#         if baggage <= 30:
#             if hours >= 2:
#                 print("Boarding Pass Issued")
#             else:
#                 print("Rejected: Check-in is too late")
#         else:
#             print("Rejected: Baggage exceeds 30 kg")
#     else:
#         print("Rejected: Visa is invalid")
# else:
#     print("Rejected: Passport is invalid")




# 11. Banking Login Security

# username = input("Enter username: ")
# password = input("Enter password: ")
# otp = input("Enter OTP: ")
# fingerprint = input("Is fingerprint verified? (yes/no): ").lower()

# if username == "admin":
#     if password == "12345":
#         if otp == "9999":
#             if fingerprint == "yes":
#                 print("Login Successful")
#             else:
#                 print("Login Failed: Fingerprint not verified")
#         else:
#             print("Login Failed: Wrong OTP")
#     else:
#         print("Login Failed: Wrong Password")
# else:
#     print("Login Failed: Invalid Username")




# 12. E-commerce Delivery

# stock = input("Is product in stock? (yes/no): ").lower()
# city = input("Is delivery in same city? (yes/no): ").lower()
# prime = input("Are you a prime member? (yes/no): ").lower()
# weather = input("Is weather clear? (yes/no): ").lower()

# if stock == "yes":
#     if city == "yes":
#         if prime == "yes":
#             print("Same Day Delivery")
#         else:
#             print("Next Day Delivery")
#     else:
#         if weather == "yes":
#             print("Delivery in 2 Days")
#         else:
#             print("Delivery in 4 Days")
# else:
#     print("Product is out of stock")



# 13. University Grade System

# internal = float(input("Enter internal marks: "))
# practical = float(input("Enter practical marks: "))
# theory = float(input("Enter theory marks: "))

# if theory >= 40:
#     if practical >= 40:
#         if internal >= 20:

#             total = internal + practical + theory

#             print("Total Marks:", total)

#             if total >= 90:
#                 print("Grade O")
#             elif total >= 80:
#                 print("Grade A+")
#             elif total >= 70:
#                 print("Grade A")
#             elif total >= 60:
#                 print("Grade B")
#             else:
#                 print("Grade C")

#         else:
#             print("Fail: Internal marks are below 20")
#     else:
#         print("Fail: Practical marks are below 40")
# else:
#     print("Fail: Theory marks are below 40")



#14. Crypto Trade Validation

# balance = float(input("Enter balance: "))
# leverage = int(input("Enter leverage: "))
# risk = float(input("Enter risk percentage: "))
# stop_loss = input("Is stop loss placed? (yes/no): ").lower()

# if balance >= 5000:
#     if leverage <= 10:
#         if risk <= 2:
#             if stop_loss == "yes":
#                 print("Trade Allowed")
#             else:
#                 print("Trade Rejected: Stop loss not placed")
#         else:
#             print("Trade Rejected: Risk is above 2%")
#     else:
#         print("Trade Rejected: Leverage is too high")
# else:
#     print("Trade Rejected: Insufficient balance")




#15. Multi-Level Login Portal

# email = input("Is email verified? (yes/no): ").lower()
# mobile = input("Is mobile verified? (yes/no): ").lower()
# aadhaar = input("Is Aadhaar verified? (yes/no): ").lower()
# face = input("Is face verification successful? (yes/no): ").lower()
# pin = input("Enter PIN: ")

# if email == "yes":
#     if mobile == "yes":
#         if aadhaar == "yes":
#             if face == "yes":
#                 if pin == "1234":
#                     print("Dashboard Access Granted")
#                 else:
#                     print("Access Denied: Wrong PIN")
#             else:
#                 print("Access Denied: Face verification failed")
#         else:
#             print("Access Denied: Aadhaar verification pending")
#     else:
#         print("Access Denied: Mobile verification pending")
# else:
#     print("Access Denied: Email verification pending")




# Final Challenge: Online Examination System

# username = input("Enter username: ")
# password = input("Enter password: ")
# face = input("Is face verification successful? (yes/no): ").lower()
# internet = float(input("Enter internet speed in Mbps: "))
# webcam = input("Is webcam working? (yes/no): ").lower()
# battery = int(input("Enter battery percentage: "))

# if username == "student":
#     if password == "12345":
#         if face == "yes":
#             if internet >= 10:
#                 if webcam == "yes":
#                     if battery >= 20:
#                         print("Start Exam")
#                     else:
#                         print("Cannot Start: Charge Laptop")
#                 else:
#                     print("Cannot Start: Fix Webcam")
#             else:
#                 print("Cannot Start: Improve Internet Speed")
#         else:
#             print("Cannot Start: Face Verification Failed")
#     else:
#         print("Cannot Start: Wrong Password")
# else:
#     print("Cannot Start: Invalid Username")


# if condition_1:
#     if condition_2:
#         if condition_3:
#             print("All conditions are true")
#         else:
#             print("Condition 3 is false")
#     else:
#         print("Condition 2 is false")
# else:
#     print("Condition 1 is false")