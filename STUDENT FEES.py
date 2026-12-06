
# Student Fee Management System

print("======= STUDENT FEE MANAGEMENT SYSTEM =======")

# 1. Taking Student Details
student_name = input("Enter Student Name: ")
registration_number = input("Enter Registration Number: ")
course_name = input("Enter Course Name: ")

# 2. Taking Fee Details
total_fees = float(input("Enter Total Course Fees: "))
amount_paid = float(input("Enter Amount Already Paid: "))
scholarship_percentage = float(input("Enter Scholarship Percentage: "))

# 3. Calculate Scholarship Amount
scholarship_amount = total_fees * scholarship_percentage / 100

# 4. Calculate Final Course Fees
final_fees = total_fees - scholarship_amount

# 5. Calculate Remaining Fees
remaining_fees = final_fees - amount_paid

# 6. Calculate Payment Completion Percentage
payment_percentage = amount_paid / final_fees * 100

# 7. Print Student Fee Receipt
print("\n========== STUDENT FEE RECEIPT ==========")

print(f"Student Name          : {student_name}")
print(f"Registration Number   : {registration_number}")
print(f"Course Name           : {course_name}")

print("-----------------------------------------")

print(f"Original Course Fees  : Rs. {total_fees:.2f}")
print(f"Scholarship Amount    : Rs. {scholarship_amount:.2f}")
print(f"Final Course Fees     : Rs. {final_fees:.2f}")
print(f"Amount Already Paid   : Rs. {amount_paid:.2f}")
print(f"Remaining Fees        : Rs. {remaining_fees:.2f}")

print("-----------------------------------------")

print(f"Payment Completion    : {payment_percentage:.2f}%")

print("=========================================")
print("Thank You!")
