def fi(n):
    if n == 0:
        return 1
    if n == 1:
        return 1
    if n >= 2:
        return fi(n - 1) + fi(n - 2)
a = []
n = int(input('请输入需要的斐波那契数列从第一项开始的项数：'))
for i in range(n):
    a.append(fi(i))
print(a)
