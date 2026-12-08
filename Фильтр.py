n = int(input())
res = ''
for i in range(n):
    s = input()
    if s[:4] == '####':
        continue
    if s[:2] == '%%':
        s = s[2:]
    res += s + '\n'

print(res, end='')