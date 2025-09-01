def setornot(number,n):
    mask=1
    if (n & mask) ==1 or (n & mask) ==0:
        if number & (1 << (n-1)):
            print("It is SET")
        else:
            print("It is NOT SET")
number=int(input("Enter a num "))
n=int(input("Enter the bits position"))
print(number,n)