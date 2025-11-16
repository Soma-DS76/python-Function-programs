def Facto(num):
    if num == 0 or num == 1:
        return 1
    return num * Facto(num-1)
num = 4
print(Facto(num))