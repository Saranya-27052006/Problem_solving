def extraLongFactorials(n):
    # Write your code here
    f = 1
    while(n != 0):
        f = f * n
        n = n - 1
    print(f)    
    return f

print(extraLongFactorials(25))    