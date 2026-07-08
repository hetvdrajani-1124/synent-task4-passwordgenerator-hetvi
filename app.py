
import string


weak_passwords = ["123456", "password", "admin", "abc123"]

while True:
    password = input("\nEnter your password: ")

    score = 0
    feedback = []

    if password.lower() in weak_passwords:
        print("❌ Very Weak Password! Common password detected.")
    else:
        
        if len(password) >= 8:
            score += 1
        else:
            feedback.append("Use at least 8 characters")

        if any(char.isupper() for char in password):
            score += 1
        else:
            feedback.append("Add at least one uppercase letter")

        if any(char.islower() for char in password):
            score += 1
        else:
            feedback.append("Add at least one lowercase letter")
 
        if any(char.isdigit() for char in password):
            score += 1
        else:
            feedback.append("Add at least one number")

        
        if any(char in string.punctuation for char in password):
            score += 1
        else:
            feedback.append("Add at least one special character")

        
        print(f"\nPassword Score: {score}/5")

        if score == 5:
            print(" Strong Password")
        elif score >= 3:
            print(" Medium Password")
        else:
            print(" Weak Password")

        
        if feedback:
            print("\nSuggestions to improve password:")
            for item in feedback:
                print("-", item)

   
    choice = input("\nDo you want to check another password? (yes/no): ").lower()

    if choice != "yes":
        print("Program Ended. Thank you!")
        break

