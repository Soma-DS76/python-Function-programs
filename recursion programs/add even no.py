def add_even (num):
        return 0 if num == 0 else (num % 10   if num % 2 == 0  else 0 )+add_even(num//10)
        
         
num=1284
print(add_even(num))
            
