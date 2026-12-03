t = int(input())

for i in range(1, t + 1):
    print(" " * (t - i) + "*" * i)
for j in range(1, t + 1):
    print(" " * j + "*" * (t - j))
