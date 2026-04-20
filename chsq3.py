n=3
start=ord('A')
for i in range(n-1,-1,-1):
    for j in range(n):
        print(chr(start+i),end=" ")

    print()