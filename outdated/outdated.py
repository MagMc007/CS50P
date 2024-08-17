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
         user_input=user_input.split()
         if user_input[0].capitalize() in months:
             user_input[0]=user_input[0].capitalize()
             break
         else:
             pass








