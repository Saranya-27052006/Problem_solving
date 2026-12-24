path = "UDDDUDUU"
def countingValleys(path):
    # Write your code here
    cur = 0
    v_c = 0
    count = 0
    for i in range(0,len(path)):
        if(path[i] == 'U'):
            cur = count
            count = count + 1
        elif(path[i] == 'D'):
            cur = count
            count = count - 1
        if(count == 0 and cur < 0):
            v_c = v_c + 1
    return v_c 

print(countingValleys(path))