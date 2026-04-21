n=5

for i in range(n):
    for j in range(n):
        if (i==2 or j==2):
            print ("x",end=" ")
        else:
            print(" ",end=" ")
       
    print()

n=5

for i in range(n):
    for j in range(n):
        if i==j:
            print ("x",end=" ")
        else:
            print(" ",end=" ")
       
    print()
print()
n=5

for i in range(n):
    for j in range(n):
        if i==j or (i+j)==n-1:
            print ("x",end=" ")
        else:
            print(" ",end=" ")
       
    print()
print()

for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print ("x",end=" ")
        else:
            print(" ",end=" ")
       
    print()
print()