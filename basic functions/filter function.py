#  to print odd no 
print(list(filter(lambda num : num % 2!=0, [1,2,3,4,5,6,7,8,9,10,11])))

# get prime no's
def prime(num):
    if num > 1:
        for val in range(2,num //2 + 1):
            if num % val == 0:
                return False
        return True
    return False
for n in filter(prime, range(1,41)):
    print(n)
 