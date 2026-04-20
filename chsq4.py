n=3
start=ord('A')
for i in range(n):
    for j in range(n-1,-1,-1):
        print(chr(start+j),end=" ")

    print()