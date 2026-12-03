t = int(input())

for tc in range(1, t + 1):
    n = int(input())

    s_market = [50000, 10000, 5000, 1000, 500, 100, 50, 10]
    # 그리디
    cnt = [0 for _ in range(len(s_market))]

    for i in range(len(s_market)):
        while s_market[i] <= n:
            cnt[i] += 1
            n -= s_market[i]

    print(f"#{tc}")
    print(*cnt)
