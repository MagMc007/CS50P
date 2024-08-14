inserted_coin=int()
while inserted_coin<=50:
    if inserted_coin in [5,10,25]:
        inserted_coin+=int(input('Insert coin: '))
        print('Amount Due:',50-inserted_coin)
    else:
        print('Amount Due: 50')
print('Change Owed: ',inserted_coin-50)
