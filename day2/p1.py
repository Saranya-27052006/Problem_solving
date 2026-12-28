def catAndMouse(x, y, z):
    if(z > x):
        diffA = z - x
    else:    
        diffA = x - z
    if(z > y):
        diffB = z - y
    else:    
        diffB = y - z    
        
    
    if(diffA < diffB):
        return 'Cat A'
    elif(diffB < diffA):
        return 'Cat B'
    elif(diffA == diffB):
        return 'Mouse C'

print(catAndMouse(1,2,3))    