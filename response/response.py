import validators

email = "example@harvard.edu"
if validators.email(input("Email: ")):
    print("Valid")
else:
    print("Invalid")

