def solution(a, b):
    total = 0

    for first, second in zip(a, b):
        total += first * second

    return total

print(solution([1, 2, 3, 4], [-3, -1, 0, 2]))
