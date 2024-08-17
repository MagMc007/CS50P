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
        m,d,y=user_input
        m=int(m)
        d=int(d)
        y=int(y)
        marker=1
        break
    else:
         user_input=user_input.split()
         if user_input[0].capitalize() in months:
             user_input[0]=user_input[0].capitalize()
             m,d,y=user_input
             d=int(d)
             y=int(y)
             marker=2
             break
         else:
             pass
if marker==1:
    if m<10 and d<10:
        print(f'{y}-0{m}-0{d}')
    elif m>10 and d<10:
        print(f'{y}-{m}-0{d}')
    elif m<10 and d>10:
        print(f'{y}-0{m}-{d}')
    else:
        print(f'{y}-{m}-{d}')
elif marker==2:
    m=months.index(m)+1
    if m<10 and d<10:
        print(f'{y}-0{m}-0{d}')
    elif m>10 and d<10:
        print(f'{y}-{m}-0{d}')
    elif m<10 and d>10:
        print(f'{y}-0{m}-{d}')
    else:
        print(f'{y}-{m}-{d}')










