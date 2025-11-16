def sum(n):
        return 0 if n == 0 else( n % 10 ) + sum(n//10) 

def niven(n):
        if n > 0:
                if n % sum(n)==0:
                        return 'niven no'  
                return 'not a niven no'     
n = 230
print(niven(n))