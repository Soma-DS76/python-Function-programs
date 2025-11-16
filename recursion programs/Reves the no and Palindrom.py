def Reverse (num,possition):
    if num == 0 and possition == 0:
        return 0
    return (num%10)*possition + Reverse (num//10,possition//10)
        
    
    
num =11
possition = 10 ** (len(str(num))-1)
print('palindrom'if Reverse(num,possition)== num else 'not palindrom')
