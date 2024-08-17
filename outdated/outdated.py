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
while True:
    user_input=input('Date: ')
    if '/' in user_input:
        user_input=user_input.split('/')
        break
    else:
         user_input=user_input.split().capitalize()
         if user_input[0] in months:
             break
         else:
             pass








