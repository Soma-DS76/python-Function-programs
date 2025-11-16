# print the prime no b/w 3 to 100
def prime(start,end):
        for num in range(start,end+1):
            if num > 2:
                for v in range(2,num//2+1):
                    if num % v == 0:
                        # return (f'not prime no {num}')
                        break
                else:
                    print(f'prime no {num}')
                    
                    
prime(3,100)