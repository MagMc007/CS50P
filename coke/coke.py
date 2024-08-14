inserted_coin = 0

while inserted_coin < 50:
    coin = int(input('Insert coin: '))
    if coin in [5, 10, 25]:
        inserted_coin += coin
        if inserted_coin < 50:
            print('Amount Due:', 50 - inserted_coin)
    else:
        print('Amount Due:', 50 - inserted_coin)

print('Change Owed:', inserted_coin - 50)

