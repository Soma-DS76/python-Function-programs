# to add two no's
print (list (map(lambda num1,num2: num1 + num2,[10,20,30,],[5,6,7])))

# To print binary values of 50 to 100 using map function
def  bin(num,sum = 0,place = 1):
    while num != 0:
        rem = num % 2
        sum = sum+(rem*place)
        place=place*10
        num //=2
    return sum
for v in map(bin , range (50,101)):
    print(v)

# user will be giveing all the eliments at the run time with spaces suparated 

print(list(map(int, input('enter the val:').split())))

print(list(map(lambda num1 ,num2: num1 + num2,list(map(int, input('enter the val:').split()))
,list(map(int, input('enter the val:').split())))))