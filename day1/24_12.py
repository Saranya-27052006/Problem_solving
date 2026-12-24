n = 7
ar = [1,2,1,2,1,3,2]
# output:2

def sockMerchant(n, ar):
    # Write your code here
    max_e = ar[0]
    for i in range(0,len(ar)):
        if(ar[i] > max_e):
            max_e = ar[i]
    p_c = 0
    for i in range(1,max_e + 1):
        count = 0
        for j in range(0,len(ar)):
            if(ar[j] == i):
                count = count + 1 
        if(count != 0):
            p_c = p_c + count // 2 
    return p_c

print(sockMerchant(n,ar))
