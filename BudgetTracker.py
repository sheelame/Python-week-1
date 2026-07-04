"""
Interactive Personal Budget Tracker
Week 1 Mini Project
"""

def get_positive_float(prompt):
    """Validate and return a positive float input"""
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("❌ Please enter a positive amount.\n")
                continue
            return value
        except ValueError:
            print("❌ Invalid input. Please enter a valid number.\n")


def main():
    print("=" * 55)
    print("PERSONAL BUDGET TRACKER".center(55))
    print("=" * 55)
    print()
    
    # Get monthly income
    print("Enter Your Monthly Income")
    print("-" * 55)
    income = get_positive_float("Enter your monthly income (in KES): ")
    print()
    
    # Get 5 expense categories
    print("Enter Your Monthly Expenses")
    print("-" * 55)
    print("Enter 5 expense categories.\n")
    
    categories = []
    amounts = []
    
    expense_labels = [
        "1. Rent",
        "2. Food/Groceries",
        "3. Transportation",
        "4. Emergency Fund",
        "5. Clothing/Personal Care"
    ]
    
    for i, label in enumerate(expense_labels, 1):
        amount = get_positive_float(f"   {label}: KES ")
        categories.append(label.split(". ")[1])
        amounts.append(amount)
    
    print()
    
    # Calculations
    total_expenses = sum(amounts)
    savings = income - total_expenses
    savings_percentage = (savings / income * 100) if income > 0 else 0
    status = "SURPLUS" if savings >= 0 else "DEFICIT"
    
    # Display formatted budget summary
    print("=" * 55)
    print("BUDGET SUMMARY".center(55))
    print("=" * 55)
    print()
    
    print(f"Monthly Income: KES {income:>12,.2f}")
    print("-" * 55)
    
    print("\nExpense Breakdown:")
    for category, amount in zip(categories, amounts):
        percentage = (amount / income * 100) if income > 0 else 0
        print(f"  • {category:<20} KES {amount:>12,.2f} ({percentage:>5.1f}%)")
    
    print("-" * 55)
    print(f"Total Expenses: KES {total_expenses:>12,.2f}")
    print()
    print(f"Savings/Deficit: KES {savings:>12,.2f}")
    print(f"Savings Rate:  {savings_percentage:>13.1f}%")
    print()
    print("=" * 55)
    print(f"Status: {status}".center(55))
    print("=" * 55)
    print()
    
    # Savings breakdown message
    if savings > 0:
        print(f" Great job! You're saving KES {savings:,.2f} per month.")
        print(f" That's {savings_percentage:.1f}% of your income!")
    else:
        deficit = abs(savings)
        print(f" You're spending KES {deficit:,.2f} more than you earn.")
        print(f" Consider reducing expenses or increasing income.")
    
    print()


if __name__ == "__main__":
    main()