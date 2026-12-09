n = 5

for i in range(1,n+1):
    print(" "*(n-i) + '*'*(2*i-1))
    # prints the upper half of the diamond

for i in range(n-1,0,-1):
    print(" "*(n-i) + '*'*(2*i-1))
    # prints the lower half of the diamond