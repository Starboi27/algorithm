t = int(input())

for i in range(1, t + 1):
    print("*" * i + " " * ((t - i) * 2) + "*" * i)

for j in range(1, t + 1):
    print("*" * (t - j) + " " * (j * 2) + "*" * (t - j))
