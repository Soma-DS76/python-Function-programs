def prime_no(num,val):
    if val==num+1:
        return 0
    if ( num % val==0):
        return 1 + prime_no(num,val+1)  
    else:
        return 0 + prime_no(num,val+1)
   
def  Reverse (num,possition):
    if num == 0 and possition == 0:
        return 0
    return (num%10)*possition + Reverse (num//10,possition//10)

num =11 
if (Reverse (num,10**(len(str(num))-1))==num and prime_no(num,1)==2):
    print('palyprime')
else:
        print('noyt palyprime')



    