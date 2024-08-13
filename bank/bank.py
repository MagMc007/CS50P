msg=input('Greeting').lower().strip().split()

if msg[0]=='hello' or msg[0]=='hello,':
    print('$0')
elif msg[0][0]=='h' and msg!='hello':
    print('$20')
else:
    print('$100')

