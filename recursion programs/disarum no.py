def Disarum (num,power):
    if num == 0:
        return 0
    return (num%10)**power + Disarum(num // 10,power-1)

num =371
power = len(str(num))
print('Disarum no' if Disarum(num,power)==num else 'not Disarum no')

