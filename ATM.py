DAILY_LIMIT = 70000

def validate_withdrawal(balance, amount):
    """
    Returns (is_valid, message) tuple based on withdrawal rules.
    """
    if amount <= 0:
        return False, "❌ Withdrawal amount must be greater than zero."
    
    if amount > balance:
        return False, "❌ Insufficient funds. Amount exceeds your balance."
    
    if amount > DAILY_LIMIT:
        return False, f"❌ Amount exceeds daily withdrawal limit of KES {DAILY_LIMIT:,}."
    
    return True, "✅ Withdrawal approved."

def main():
    print("=== ATM Withdrawal Validator ===")
    balance = float(input("Enter current balance (KES): "))
    amount = float(input("Enter withdrawal amount (KES): "))

    is_valid, message = validate_withdrawal(balance, amount)
    print(f"\n{message}")

    if is_valid:
        new_balance = balance - amount
        print(f"New balance: KES {new_balance:,.2f}")

if __name__ == "__main__":
    main()