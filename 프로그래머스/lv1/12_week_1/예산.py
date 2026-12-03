def solution(d, budget):
    d.sort()

    cnt = 0

    for idx in range(len(d)):
        if budget >= d[idx]:
            budget -= d[idx]
            cnt += 1
        else:
            break

    return cnt


print(solution([1, 3, 2, 5, 4], 9))
