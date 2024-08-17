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
            user_input = user_input.split('/')
            m, d, y = user_input
            m = int(m)
            d = int(d)
            y = int(y)
            break
        #when input is month day,yr
        elif ',' in user_input:
            md , y= user_input.split(',')
            m , d= md.split()
            d = int(d)
            y = int(y)
                #adding one for indexing starts from 0
            m = months.index(m)+1

            break
        if m<12 or d>31 or m>1 or d<1:
            raise DateError

        print(f'{y:04}-{m:02}-{d:02}')

        break
    except (DateError, IndexError):
        pass`















