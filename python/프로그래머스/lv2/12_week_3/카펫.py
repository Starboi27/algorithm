def solution(brown, yellow):
    total = brown + yellow

    for h in range(1, total + 1):
        for w in range(h, total + 1):
            if (w - 2)(h - 2) == yellow:
                print(h, w)


print(solution(8, 1))
