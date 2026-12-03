import sys

sys.stdin = open(r"C:\Users\dlckd\알고리즘\SWEA\D3\input.txt", "r")

t = 1

for tc in range(1, t + 1):
    n = int(input())
    ## 앞과 뒤 에 0, 0 이 있음
    building = list(map(int, input().split()))

    result = 0
    for i in range(2, n - 2):
        highest = max(
            building[i - 2],
            building[i - 1],
            building[i + 1],
            building[i + 2],
        )

        if building[i] > highest:
            result += building[i] - highest

    print(result)


# 현재 빌딩이 highest보다 커야 조망권이 확보가 됨 ㅇㅋ?
