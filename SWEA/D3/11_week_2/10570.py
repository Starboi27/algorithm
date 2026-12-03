import sys

sys.stdin = open(r"C:\Users\dlckd\알고리즘\SWEA\D3\input.txt", "r")


def is_palin(i):
    if str(i) == str(i)[::-1]:
        return True


t = int(input())

for tc in range(1, t + 1):
    n, m = map(int, input().split())
    arr = [val for val in range(n, m + 1)]

    result = []
    for i in arr:
        root = int(i**0.5)
        if is_palin(i):
            if root**2 == i and is_palin(root):
                result.append(i)

    print(f"#{tc} {len(result)}")

# 펠린드롬인지, 제곱근이 맞는지 제곱근이 펠린드롬인지
