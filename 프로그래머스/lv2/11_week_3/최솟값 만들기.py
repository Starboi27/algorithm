def solution(A, B):
    A.sort()
    B.sort(reverse=1)

    result = 0
    for a, b in zip(A, B):
        result += a * b
    return result


print(solution([1, 4, 2], [5, 4, 4]))

# 그리디 탐색으로 풀어보기
