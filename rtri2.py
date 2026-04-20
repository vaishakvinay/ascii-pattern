n=5
for i in range(n,0,-1):
    for j in range(1,i+1):
        print('*', end=' ')
    print()

print()

n=5
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(j, end=' ')
    print()

print()


n=5
for i in range(1,n+1):
    for j in range(n-i+1):
        print(i, end=' ')
    print()

print()

n=5
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(i, end=' ')
    print()

print()

n=5
for i in range(1,n+1):
    for j in range(n,i-1,-1):
        print(j, end=' ')
    print()

print()

n=5
start=ord('A')
for i in range(n-1,-1,-1):
    for j in range(0,i+1):
        print(chr(start +i), end=' ')
    print()
print()

n=5
start=ord('A')
for i in range(n,0,-1):
    for j in range(i):
        print(chr(start +j), end=' ')
    print()
print()

n=5
start=ord('A')
for i in range(n,0,-1):
    for j in range(i):
        print(chr(start +j), end=' ')
    print()
print()

n = 5
start = ord('A')

for i in range(n, 0, -1):
    for j in range(i):
        print(chr(start + (n - i)), end=" ")
    print()
print()

n = 5
start = ord('A')

for i in range(n, 0, -1):
    for j in range(i):
        print(chr(start + (n - 1 - j)), end=" ")
    print()