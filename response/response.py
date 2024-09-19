import validators

email = "example@example.example"
if validators.email(input("Email: ").strip()):
    print("Valid")
else:
    print("Invalid")

