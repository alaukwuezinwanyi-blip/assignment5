# collecting user information
user_name = input("Enter your name: ").capitalize()
user_gender = input("Enter your gender (M/F): ").upper()
user_age = int(input("Enter your age: "))

# List of Departyments under Okoro and sons
CustomerCare = []
Engineering = []
Admin = []
Security = []

#Conditional Statement Logic for Screening and Qualifying Employees
if user_age >= 18 and user_age < 25 and user_gender == "M" or user_age < 31 and user_gender == "F":
    CustomerCare.append(user_name)
    print(f"{user_name}, you are qualified to join the CustomerCare Department.")
elif user_age >= 25 and user_age < 45 and user_gender == "M":
    Engineering.append(user_name)
    print(f"{user_name}, you are qualified to join the Engineering.")
elif user_gender == "F" and user_age <= 50:
    Admin.append(user_name)
    print(f"{user_name}, you are qualified to join the Admin Department")
elif user_gender == "M" and user_age >= 45:
    Security.append(user_name)
    print(f"{user_name}, you are qualified to join the security Department.")
else:
    print(f"Sorry, {user_name}, you're not eligible.")
    
    
