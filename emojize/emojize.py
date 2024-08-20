import emoji


def main():
    user_input = input("Input: ").split(',').strip()
    
    print(emoji.emojize(user_input))


main()
