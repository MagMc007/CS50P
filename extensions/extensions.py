user_inp=input('enter file name').lower().split('.')
match user_inp[1]:
    case '.gif':
        print('image/.gif')
