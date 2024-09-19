import validators

email = "example@example.edu"
if validators.email(input("Email: ").strip()):
    print("Valid")
else:
    print("Invalid")

