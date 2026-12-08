kor = ''
dl = ''

while True:
    s = input()
    if s == 'стоп':
        break
    if kor == '' or len(s) < len(kor):
        kor = s
    if dl == '' or len(s) > len(dl):
        dl = s

flag = True
for c in kor:
    if c not in dl:
        flag = False
        break

if flag:
    print('ДА')
else:
    print('НЕТ')