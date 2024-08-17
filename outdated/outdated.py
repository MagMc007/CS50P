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
    user_input = input('Date: ')
    #when input is mm/dd/yyyy
    try:
        if '/' in user_input:
            m, d, y = user_input.split('/')
            m = int(m)
            d = int(d)
            y = int(y)

        #when input is month day,yr
        elif ',' in user_input:
            md , y= user_input.split(',')
            m , d= md.split()
            d = int(d)
            y = int(y)
            m = months.index(m)+1

        elif not ',' in user_input:
            raise ValueError
        
        if m>12 or d>31 or m<1 or d<1:
            raise ValueError

        print(f'{y:04}-{m:02}-{d:02}')

        break

    except (ValueError, IndexError):
        pass















