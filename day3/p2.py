def utopianTree(n):
    # Write your code here
    lc = 1
    h = 1
    if(n == 0):
        return h
    
    while(lc <= 60):
        if(lc % 2 != 0):
            h = h + h
        elif(lc % 2 == 0):
            h = h + 1
        if(lc == n):
            return h
        lc = lc + 1


print(utopianTree(1))       