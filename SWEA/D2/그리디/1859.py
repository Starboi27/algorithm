t = int(input())

for tc in range(1, t + 1):
    n = int(input())
    arr = list(map(int, input().split()))

    total = 0
    max_price = 0

    for i in range(n-1, -1, -1):
        if max_price < arr[i]:
            max_price = arr[i]
        else:
            total += max_price - arr[i]

    print(f"#{tc} {total}")
