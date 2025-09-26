n = int(input("Enter a number: "))
no = 2
while no <= n:
    flag = 0
    i = 2
    while i < no:
        if no % i == 0:
            flag = 1
            break
        i += 1
    if flag == 0:
        print(no)
    no += 1
