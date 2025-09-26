n = int(input("Enter a number: "))
for no in range(2, n+1):
    flag = 0
    for i in range(2,no):
        if no%i==0:
            flag = 1
            break
    if flag == 0:
        print(no)
