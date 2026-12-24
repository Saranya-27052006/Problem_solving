keyboards = [40, 50]
drives = [40, 50]
b = 100

def getMoneySpent(keyboards, drives, b):
    
    final_bud = -1
    for i in range(0,len(keyboards)):
        max_b = -1
        for j in range(0,len(drives)):
            if(keyboards[i] + drives[j] > max_b and keyboards[i] + drives[j] <= b):
                max_b = keyboards[i] + drives[j]
        
        if(max_b > final_bud):        
            final_bud = max_b
    return final_bud                


getMoneySpent()