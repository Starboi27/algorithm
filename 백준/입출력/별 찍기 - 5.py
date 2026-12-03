t = int(input())

for tc in range(1, t + 1):
    print(" " * (t - tc) + "*" * tc + "*" * (tc - 1))
