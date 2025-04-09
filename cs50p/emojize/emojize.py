import inflect

p = inflect.engine()

def main():
    name_list = []
    print("Enter names, one per line (press Ctrl+D when done):")

    while True:
        try:
            name = input().strip().capitalize()
            if name:  # Ensure non-empty input
                name_list.append(name)
        except EOFError:
            break  # End input on Ctrl+D

    # Ensure at least one name was entered before proceeding
    if name_list:
        result = p.join(name_list)
        print(f"Adieu, adieu, to {result}")
    else:
        print("No names were entered. Exiting.")

if __name__ == "__main__":
    main()

