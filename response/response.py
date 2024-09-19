import validators

email = "username@domain.extension"
if validators.email(input("Email: ").strip()):
    print("Valid")
else:
    print("Invalid")

