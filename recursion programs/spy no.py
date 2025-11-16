def spy (num,sum=0,mul=1):
    if num == 0:
        return sum==mul
    rem = num % 10
    return spy(num//10,sum+rem,mul*rem)
num = 123
if spy(num):
    print(f'{num} is spy no')
else:
    print(f'{num} is not')