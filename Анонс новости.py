m = int(input())
n = int(input())
for i in range(n):
    s = input()
    if len(s) <= m:
        print(s)
    else:
        print(s[:m-3] + '...')