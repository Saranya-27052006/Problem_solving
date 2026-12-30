def viralAdvertising(n):
    # Write your code here
    shared = 5
    liked = shared // 2
    i = 1
    
    while(i < n):
        shared = shared // 2 * 3
        liked = liked + shared // 2
        i = i+ 1
    return liked  

print(viralAdvertising(3))    