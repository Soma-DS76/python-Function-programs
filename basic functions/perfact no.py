def Perfact(num,val=1,sum=0):
    for val in range (1,num//2+1):
        if num % val == 0:
            sum += val
    if num == sum :
        return('perfact no',sum)
    else:
         return('not perfact no',sum)
num=28 
print(Perfact(num))
