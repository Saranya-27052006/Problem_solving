def angryProfessor(k, a):
    # Write your code here
    nc = 0
    for i in range(0,len(a)):
        if(a[i] < 0 or a[i] == 0):
            nc = nc + 1
    
    
    if(nc >= k):
        return "NO"
    else:
        return "YES" 



print(angryProfessor(3,[-1,-3,4,2]))    