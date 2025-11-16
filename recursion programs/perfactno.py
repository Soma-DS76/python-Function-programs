def pn(n,v=1,sum=0):
    if n == v:
        return sum == n
    if n % v==0:
        sum+=v
    return pn(n,v+1,sum)
n=int(input('Enther the no : '))
print ((f'{n} is perfact no') if pn(n) else  (f'{n} is not perfact no'))
# if pn(n):
#     print(f'{n} is perfact no')
# else:
#     print(f'{n} is not perfact no')