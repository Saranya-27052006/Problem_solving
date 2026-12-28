def pickingNumbers(a):
    # Write your code here
    mc = 0
    for i in range(0,len(a)):
        j = 0
        count = 0
        while(j < len(a)):
            if(a[i] == a[j] or a[j] == a[i] + 1):
                count = count + 1
            j = j + 1
        if(count > mc):
            mc = count
    return mc 


print(pickingNumbers([4,6,5,3,3,1]))    