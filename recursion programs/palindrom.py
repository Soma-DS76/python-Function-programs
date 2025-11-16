def palindrom(n,rev=0,  dumy = None):
    if dumy is None:
        dumy = n
    if n == 0:
        return dumy == rev
    rev = (rev*10)+(n % 10)
    return palindrom(n//10,rev,dumy)
n = 121
if palindrom(n):
    print(f'{n} is palindrom')
else:
    print(f'{n} is not a palindrom')