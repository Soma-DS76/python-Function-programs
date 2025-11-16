def Revers(num,dub,result=0):
    while num != 0:
        rem = num % 10
        result = result * 10 + rem
        num //=10
    if result == dub :
        return result,'posible'
    return 'not posible'

num = 434
rev = Revers((num),num)
print (rev)

