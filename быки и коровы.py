a = input()
b = input()
b1 = 0
b2 = 0
for i in range(len(a)):
    if a[i] == b[i]:
        b1 += 1
    elif a[i] in b:
        b2 += 1
print(b1, b2)