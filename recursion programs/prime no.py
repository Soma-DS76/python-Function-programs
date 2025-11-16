# def prime_no(num,v):
#     if num <= 2:
#         return False
#     else:
#        for v in range (2,num//2+1):
#            if num % v == 0:
#                return f'{v} False'
#            else:
#                return f'{v} True'      
#    #  if val==num+1:
#    #      return 0
#    #  if ( num % val==0):
#    #      return 1 + prime_no(num,val+1)  
#    #  else:
#    #      return 0 + prime_no(num,val+1)
# num = 100
# v = 0
# # print('prime no'if prime_no(num,v)==2 else 'not prime')
# print(prime_no(num,v))



# ptint prino between 3 to 100
def is_prime(num,val=2):
        if num <= 2:
                return False
        if val * val >num:
                return True
        if num % val == 0:
                return False
        return is_prime(num,val+1)
def prime_nums(start,end):
        if start > end :
                return
        if is_prime(start):
                print (start)
        prime_nums(start+1,end)
                    
                    
prime_nums(3,100)

 