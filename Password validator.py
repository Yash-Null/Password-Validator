try:
    x = input('enter the password ::\n')
    if len(x)<8 :
        raise ValueError('Password must have 8 character :')
    for char in x :
        if char.isdigit():
            break 
    else:
        raise ValueError('password must contain the 1 Digit :')
    for c in x:
        if x.capitalize():
            break
    else:
        raise ValueError('pass must contain 1 capital letter in start :')
    for i in x :
        if not i.isalnum():
            break
    print(f'password is valid {x}' )
    
except Exception as e:
    print(f"Error: {e}")