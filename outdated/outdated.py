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
    try:
        #when input is in mm/dd/yyyy
        if '/' in user_input:
            user_input=user_input.split('/')
            m,d,y=user_input
            m=int(m)
            d=int(d)
            y=int(y)
            break
        #when iput is in month day,yr
        elif ',' in user_input:
            user_input=user_input.split()

            if user_input[0].capitalize() in months:
                user_input[0]=user_input[0].capitalize()
                m,dy=user_input
                d,y=dy.strip(',')
                d=int(d)
                y=int(y)
                m=months.index(m)+1
                break

            else:
                pass

        if m<10 and d<10:
            print(f'{y}-0{m}-0{d}')
        elif m>10 and d<10:
            print(f'{y}-{m}-0{d}')
        elif m<10 and d>10:
            print(f'{y}-0{m}-{d}')
        else:
            print(f'{y}-{m}-{d}')
    except ()












