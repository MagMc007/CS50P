text=input('Input: ')
shortened=str()
for letter in text:
    if letter in [A,I,E,O,U,a,i,e,o,u]:
        pass
    else:
        shortened+=letter
print(f'Output:{shortened}')
