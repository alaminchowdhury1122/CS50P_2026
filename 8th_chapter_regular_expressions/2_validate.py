import validate

email = input("What's your email? ").strip()

if validate.email(email):
    print("Valid")
else:
    print("Invalid")