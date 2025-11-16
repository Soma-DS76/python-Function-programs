def Strong_no(num):
    if num == 0:
        return 0
    return Fact(num % 10)+(Strong_no(num//10))

def Fact(num):
    if num == 0 or num == 1:
        return 1
    return num*(Fact(num-1))
num =145
print('strong' if Strong_no(num)==num else 'not strong',num,Strong_no(num))