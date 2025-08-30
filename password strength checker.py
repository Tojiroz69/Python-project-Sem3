import re


dictionary_words = ["password", "admin", "user", "qwerty", "login", "abc123"]

def check_password_strength(password):
    score = 0

    
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1

    
    if re.search(r"[A-Z]", password):
        score += 1

    
    if re.search(r"[a-z]", password):
        score += 1

    
    if re.search(r"[0-9]", password):
        score += 1

    
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    
    if not any(word in password.lower() for word in dictionary_words):
        score += 1

    
    if password.lower() not in ["123456", "password", "admin", "letmein"]:
        score += 1

    
    print(f"\nTotal Score: {score}/8")
    if score <= 3:
        print("Password Strength: Weak ❌")
    elif score <= 6:
        print("Password Strength: Moderate ⚠️")
    else:
        print("Password Strength: Strong ✅")


user_pass = input("Enter your password: ")
check_password_strength(user_pass)
