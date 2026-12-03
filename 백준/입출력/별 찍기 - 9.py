t = int(input())

for i in range(1, t + 1):
    print(" " * (i - 1) + "*" * (t * 2 - (2 * i - 1)))
    # 9, 7, 5, 3, 1 : t*2 -2*-1
for j in range(1, t):
    print(" " * (t - j - 1) + "*" * (2 * j + 1))
