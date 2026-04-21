n=5
for i in range(n,0,-1):
    for j in range (n-i):
        print(" ",end=" ")
    for j in range(i):
        print("*", end=" ")
    print()

print()

n=5
for i in range(n,0,-1):
    for j in range (n-i):
        print(" ",end=" ")
    for j in range(i):
        print(i, end=" ")
    print()

print()
n=5
for i in range(n,0,-1):
    for j in range (n-i):
        print(" ",end=" ")
    for j in range(i):
        print(j+1, end=" ")
    print()

print()

n=5
start=ord('A')
for i in range(n,0,-1):
    for j in range (n-i):
        print(" ",end=" ")
    for j in range(i):
        print(chr(start +i-1), end=" ")
    print()

print()


n=5
start=ord('A')
for i in range(n,0,-1):
    for j in range (n-i):
        print(" ",end=" ")
    for j in range(i):
        print(chr(start +j), end=" ")
    print()

print()