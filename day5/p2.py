def squares(a, b):
    # Write your code here
    i = 1
    count = 0
    while(i <= b):
        sq = i * i
        if(sq >= a and sq <= b):
            count = count + 1
        elif(sq > b):
            break
            
        i = i + 1
    return count


print(squares(24,49))    