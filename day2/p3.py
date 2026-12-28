def hurdleRace(k, height):
    # Write your code here
    me = height[0]
    for i in range(0,len(height)):
        if(height[i] > me):
            me = height[i]
    if(me > k):
        return me-k
    else:
        return 0 


print(hurdleRace(4,[1,6,3,5,2]))        