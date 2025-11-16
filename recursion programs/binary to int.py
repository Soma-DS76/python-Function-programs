def Binary(num,possi):
    if num == 0:
        return 0
    return (num%2)*possi + Binary (num//2,possi*10)

num =14
possi =1
print(Binary(num,possi))

