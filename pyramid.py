n=5
for i in range(n):
    for j in range (n-i-1):
        print(" ",end=" ")
    for j in range (2*i+1):
        print("*",end=" ")
    for j in range (n-i-1):
        print(" ",end=" ")
    print()

print()

n=5
for i in range(n):
    for j in range (i):
        print(" ",end=" ")
    for j in range(2*(n - i) - 1):
        print("*",end=" ")
    for j in range (i):
        print(" ",end=" ")
    print()

print()
n=5
for i in range(n):
    for j in range (n-i-1):
        print(" ",end=" ")
    for j in range (2*i+1):
        print("*",end=" ")
    for j in range (n-i-1):
        print(" ",end=" ")
    print()
for i in range(n-1):
    for j in range (i+1):
        print(" ",end=" ")
    for j in range(2*(n - i - 2) + 1):
        print("*",end=" ")
    for j in range (i+1):
        print(" ",end=" ")
    print()
print()

n = 4

for i in range(n):   

    # spaces
    for j in range(n - i - 1):
        print(" ", end=" ")
    
    # increasing
    for j in range(1, i+2):
        print(j, end=" ")
    
    # decreasing
    for j in range(i, 0, -1):
        print(j, end=" ")
    
    print()
print()

n=5
for i in range(n+1):
    for j in range(i):
        print('*', end=' ')
    print()
for i in range(n-1,-1,-1):
    for j in range(i):
        print('*', end=' ')
    print()

print()

n=5
for i in range(1,n+1):
    for j in range(n-i):
        print(' ', end=' ')
    for j in range(i):
        print('*', end=' ')
    print()
for i in range(n-1,0,-1):
    for j in range(n-i):
        print(' ', end=' ')
    for j in range(i):
        print('*', end=' ')
    print()

print()

n = 5

# upper part
for i in range(1, n+1):
    # left wing
    for j in range(i):
        print("*", end=" ")
    
    # middle spaces
    for j in range(2*(n - i)):
        print(" ", end=" ")
    
    # right wing
    for j in range(i):
        print("*", end=" ")
    
    print()
for i in range(n-1, 0, -1):
    for j in range(i):
        print("*", end=" ")
    
    for j in range(2*(n - i)):
        print(" ", end=" ")
    
    for j in range(i):
        print("*", end=" ")
    
    print()
print()


n=5
for i in range(n):
    for j in range (i):
        print(" ",end=" ")
    for j in range(2*(n - i) - 1):
        print("*",end=" ")
    for j in range (i):
        print(" ",end=" ")
    print()

for i in range(1,n):
    for j in range (n-i-1):
        print(" ",end=" ")
    for j in range (2*i+1):
        print("*",end=" ")
    for j in range (n-i-1):
        print(" ",end=" ")
    print()

print()

n = 4

# top
for i in range(1, n+1):
    # spaces
    for j in range(n - i):
        print(" ", end=" ")
    
    # hollow stars
    for j in range(2*i - 1):
        if j == 0 or j == 2*i - 2:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    
    print()

# bottom
for i in range(n-1, 0, -1):
    # spaces
    for j in range(n - i):
        print(" ", end=" ")
    
    # hollow stars
    for j in range(2*i - 1):
        if j == 0 or j == 2*i - 2:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    
    print()