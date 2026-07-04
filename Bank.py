# ===== BANK LOGIN SYSTEM =====

username = input("Username: ")
password = input("Password: ")

if username == "sheelame":
    if password == "Sheela@21":
        print("✓ Access Granted. Welcome, Shee!")
    else:
        print("❌ Wrong password. Account may be locked.")
else:
    print("❌ User not found in the system.")

# ===== LOAN ELIGIBILITY =====

age = int(input("Age: "))
salary = float(input("Salary (KES): "))

if age >= 21:
    if salary >= 30000:
        max_loan = salary * 3
        print(f"✓ Loan Approved! Maximum Loan: KES {max_loan:,.0f}")
    else:
        print("❌ Salary below minimum (KES 30,000).")
else:
    print("❌ Age below minimum requirement (21 years).")