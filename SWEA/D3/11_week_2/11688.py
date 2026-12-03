import sys

sys.stdin = open(r"C:\Users\dlckd\알고리즘\SWEA\D3\input.txt", "r")

t = int(input())

for tc in range(1, t + 1):
    a = 1
    b = 1

    path = input().strip()

    node = []

    for i in path:
        if i == "L":
            b = a + b
        else:
            a = a + b

    print(node, a, b)

# 복습해도 어렵네
