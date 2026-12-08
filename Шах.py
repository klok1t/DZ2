n = int(input())

for i in range(n, 0, -1):
    line = ''
    for k in range(n):
        line += chr(ord('A') + k) + str(i) + ' '
    print(line)