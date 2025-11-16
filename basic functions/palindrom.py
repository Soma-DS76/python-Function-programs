def Palindrom(num,rev = 0):
    dup = num
    while num !=0:
        rem = num %  10
        rev = rev*10 + rem
        num //= 10
    if rev == dup:
      return 'palindrom',rev
    else:
        return('not'),rev
    

num = 434
print(Palindrom(num))


# using map function
def reverse(n,res=0):
    dup = n
    while n != 0:
        rem = n % 10
        res = res*10+rem
        n//=10
    if dup==res:
        return 'palindrom'
    return 'not'

mapoj=map(reverse,[454,456,767,980,929])
for i in (mapoj):
   print(i) 