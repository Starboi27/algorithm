t = int(input())

for tc in range(1, t + 1):
    n = input()
    m = "0"
    cnt = 0

    for i in range(len(n)):
        if n[i] != m:
            cnt += 1
            m = n[i]

    print(f"#{tc} {cnt}")