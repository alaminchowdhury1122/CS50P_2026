#import validate
#
#email = input("What's your email? ").strip()
#
#if validate.email(email):
#    print("Valid")
#else:
#    print("Invalid")


import validate
email = input("Enter your email? ").strip()

if validate.email(email):
    print("validate")

else:
    print("invalid")

