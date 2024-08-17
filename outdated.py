months=[
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

user_input=input('Date: ')
if '/' in user_input:
    user_input=user_input.split('/')
else:
    user_input=user_input.split().capitalize()
print(user_input)






