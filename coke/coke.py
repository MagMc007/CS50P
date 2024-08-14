# Initialize the total amount inserted to 0
inserted_coin = 0

# Continue prompting the user until the total amount inserted is at least 50 cents
while inserted_coin < 50:
    # Prompt the user to insert a coin
    coin = int(input('Insert coin: '))

    # Check if the inserted coin is an accepted denomination
    if coin in [5, 10, 25]:
        inserted_coin += coin
        # Print the amount due after a valid coin is inserted
        if inserted_coin < 50:
            print('Amount Due:', 50 - inserted_coin)
    else:
        # If the coin is not valid, print the current amount due without changing the total
        print('Amount Due:', 50 - inserted_coin)

# After the loop ends, print the change owed
print('Change Owed:', inserted_coin - 50)
