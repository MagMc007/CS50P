text=input('Input: ')
vowels=['A','I','E','O','U','a','i','e','o','u']
shortened=str()
for letter in text:
    if letter in vowels:
        pass
    else:
        shortened+=letter
print(f'Output:{shortened}')
