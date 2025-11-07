
# Net_Salary_Calculations.py
# Task 20 - Calculate Net Salary (Kenya Payroll System)
# Author: Tonny Karanja

# Input: Basic salary and benefits
basic_salary = float(input("Basic Salary: "))
benefits = float(input("Benefits: "))

# Step 1: Calculate Gross Salary
gross_salary = basic_salary + benefits

# Step 2: Calculate NHIF based on Kenya NHIF rates
def calculate_nhif(gross):
    if gross <= 5999:
        return 150
    elif gross <= 7999:
        return 300
    elif gross <= 11999:
        return 400
    elif gross <= 14999:
        return 500
    elif gross <= 19999:
        return 600
    elif gross <= 24999:
        return 750
    elif gross <= 29999:
        return 850
    elif gross <= 34999:
        return 900
    elif gross <= 39999:
        return 950
    elif gross <= 44999:
        return 1000
    elif gross <= 49999:
        return 1100
    elif gross <= 59999:
        return 1200
    elif gross <= 69999:
        return 1300
    elif gross <= 79999:
        return 1400
    elif gross <= 89999:
        return 1500
    elif gross <= 99999:
        return 1600
    else:
        return 1700

nhif = calculate_nhif(gross_salary)

# Step 3: Calculate NSSF (6% capped at 18,000 gross)
nssf = 0.06 * min(gross_salary, 18000)

# Step 4: Calculate NHDF (1.5% of gross salary)
nhdf = 0.015 * gross_salary

# Step 5: Calculate Taxable Income
taxable_income = gross_salary - (nhif + nssf + nhdf)

# Step 6: Calculate PAYEE (Kenya PAYE tax brackets)
def calculate_payee(income):
    if income <= 24000:
        return income * 0.10
    elif income <= 32333:
        return (24000 * 0.10) + (income - 24000) * 0.25
    else:
        return (24000 * 0.10) + (8333 * 0.25) + (income - 32333) * 0.30

payee = calculate_payee(taxable_income)

# Step 7: Calculate Net Salary
net_salary = gross_salary - (nhif + nhdf + nssf + payee)

# Step 8: Display Results
print("\n--- Kenya Payroll Summary ---")
print(f"Basic Salary: {basic_salary:,.2f}")
print(f"Benefits: {benefits:,.2f}")
print(f"Gross Salary: {gross_salary:,.2f}")
print(f"NHIF Deduction: {nhif:,.2f}")
print(f"NSSF Deduction: {nssf:,.2f}")
print(f"NHDF Deduction: {nhdf:,.2f}")
print(f"PAYEE (Tax): {payee:,.2f}")
print(f"Net Salary: {net_salary:,.2f}")
print("------------------------------")
