n = int(input("Enter a number: "))
flag = 0
i = 2
while i < n//2+1:
    if n%i==0:
        flag = 1
        break
    i=+1
if flag>=1 or n == 1:
    print(n, "is not a prime number.")
else:
    print(n, "is a prime number.")