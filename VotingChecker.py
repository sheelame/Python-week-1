from datetime import datetime

def check_voting_eligibility(age, id_number):
    """Check if a citizen is eligible to vote."""
    id_str = str(id_number)
    
    age_valid = age >= 18
    id_valid = len(id_str) == 8 and id_str.isdigit()
    
    return age_valid and id_valid

def get_next_election_year():
    """Kenya holds general elections every 5 years. Last one was 2022."""
    last_election_year = 2022
    current_year = datetime.now().year
    
    next_election = last_election_year
    while next_election <= current_year:
        next_election += 5
    
    return next_election

def main():
    print("=== Voting Eligibility Checker ===")
    age = int(input("Enter your age: "))
    id_number = input("Enter your 8-digit ID number: ")

    if check_voting_eligibility(age, id_number):
        print("\n✅ You are ELIGIBLE to vote.")
        print(f"Next election year: {get_next_election_year()}")
    else:
        print("\n❌ You are INELIGIBLE to vote.")
        if age < 18:
            print("Reason: You must be at least 18 years old.")
        if not (len(str(id_number)) == 8 and str(id_number).isdigit()):
            print("Reason: ID number must be exactly 8 digits.")

if __name__ == "__main__":
    main()