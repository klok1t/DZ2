s = input()
ok = "abcdefghijklmnopqrstuvwxyz0123456789_"
for c in s:
    if c not in ok:
        print("Неверный символ:", c)
        break
else:
    print('OK')