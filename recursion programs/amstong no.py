def Armstrong (num,power):
    if num == 0:
        return 0
    return (num%10)**power + Armstrong (num // 10,power)

num =371
power = len(str(num))
print('Armstrong' if Armstrong (num,power)==num else 'not Armstrong')
