
def repeatedString(s, n):
    # Write your code here
    a_count = s.count('a')
    
    no_of_str = n // len(s)
    no_of_a = no_of_str * a_count
    
    n = n % len(s)
    res = ""
    i = 0
    while(n != 0):
        res = res + s[i]
        i = i + 1
        n = n - 1
    return no_of_a + res.count('a')

print(repeatedString("aba",10))    