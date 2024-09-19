import validators

email = "example@harvard.edu"
if validators.email(input("Email: ").strip()):
    print("Valid")
else:
    print("Invalid")

