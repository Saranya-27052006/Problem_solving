def findDigits(n):
    # Write your code here
    count = 0
    org = n
    while(n != 0):
        dig = n % 10
        if(dig != 0 and org % dig == 0):
            count = count + 1
        n = n // 10
    return count 


print(findDigits(124))    