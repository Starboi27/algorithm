def solution(d, budget):
    d.sort()
    cnt = 0
    for idx in range(len(d)):
        if budget < d[idx]:
            break
        budget -= d[idx]
        cnt += 1

    return cnt


print(solution([1, 3, 2, 5, 4], 9))
print(solution([2, 2, 3, 3], 10))
