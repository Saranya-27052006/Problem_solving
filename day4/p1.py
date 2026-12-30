def beautifulDays(i, j, k):
    # Write your code here
    def revnum(n):
        rev = 0
        while(n != 0):
            rev = rev*10 + n%10
            n = n//10
        return rev 
        
        
    bd = 0       
    while(i <= j):
        rev_i = revnum(i)
        diff = abs(i - rev_i)
        if(diff % k == 0):
            bd = bd + 1
        i = i + 1     
    return bd    

print(beautifulDays(20,23,6))


