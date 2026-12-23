def solution(n):
    num = [i for i in range(1, n + 1)]
    cnt = 0

    for idx in range(len(num)):
        result = 0
        for jdx in range(idx, len(num)):
            result += num[jdx]  # sum대신 누적합 사용
            if result == n:
                cnt += 1
            elif result > n:
                break  # 목표값을 초과하면 정답이 될 수 없으므로 종료
    return cnt


print(solution(15))

# 복습
# sum(): 리스트의 원소 개수만큼 연산이 발생함 → O(N)
# 누적합: 기존 합에 현재 값만 더함 → O(1)
# 누적합은 이전 계산 결과를 재사용하여 중복 연산을 줄임
