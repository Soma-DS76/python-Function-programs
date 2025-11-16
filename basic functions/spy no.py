def spy (num,sum=0,mul=1):
    while num != 0:
        rem = num % 10
        sum += rem
        mul = mul * rem
        num//=10
    if sum == mul :
        return 'spy no'
    else: 
        return 'not spy no'
num = 123 
print(spy(num))