n = int(input())
for i in range(n):
    s = input()
    if s[:3] == 'не ' or s[:3] == 'Не ':
        print(s[3:])
    else:
        print(s)