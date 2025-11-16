def Happy(num):
    if num > 9:
        return Happy(sq(num))
    return num == 1 or num == 7

def sq(num):
    if num == 0:
        return 0
    return (num % 10)**2 + sq(num//10)


num =13
print('Happy_no'if Happy(num) else 'not Happy_no')