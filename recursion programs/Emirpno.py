def prime_no(num,val):
    if val==num+1:
        return 0
    if (num % val==0):
        return 1 + prime_no(num,val+1)  
    else:
        return 0 + prime_no(num,val+1)
 
def Reverse(num,position):
    if num == 0:
        return 0
    return (num % 10)*position + Reverse (num//10,position//10)

def is_Emirp(num):
    ans = Reverse(num,10**(len(str(num))-1))
    if prime_no(num,1) == 2 and ans != num and prime_no(ans,1) == 2:
        return True
    return False

num = 134
if (is_Emirp(num)): 
    print('is EMIRP NO')
else:
    print('not EMIRP No')