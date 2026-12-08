s = input()
n = input()
c = input()

try:
    p = int(n)
except:
    print('ОШИБКА')
    exit()

if p <= 0:
    print('ОШИБКА')
elif len(c) != 1:
    print('ОШИБКА')
elif p > len(s):
    print('ОШИБКА')
elif s[p-1] == c:
    print('ДА')
else:
    print('НЕТ')