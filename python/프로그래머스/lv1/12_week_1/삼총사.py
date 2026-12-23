def solution(number):
    cnt = 0
    for idx in range(len(number)):
        for jdx in range(idx + 1, len(number)):
            for kdx in range(jdx + 1, len(number)):
                num = number[idx] + number[jdx] + number[kdx]

                if num == 0:
                    cnt += 1

    return cnt


print(solution([-2, 3, 0, 2, -5]))
print(solution([-3, -2, -1, 0, 1, 2, 3]))
print(solution([-1, 1, -1, 1]))

# 복습 포인트
# 1. 가장 안쪽 반복문부터 반복을 완료한 후 외부 인덱스가 증가함
# 2. range()는 종료값을 포함하지 않음
# 3. range(4, 4)는 빈 범위이므로 반복문을 실행하지 않음
# 4. 빈 range는 IndexError를 발생시키지 않음
# 5. 내부 반복문이 실행되지 않아도 외부 반복문은 계속 진행함
# 6. 상위 반복문이 실행되지 않으면 하위 반복문에도 진입하지 않음
# 7. 원소의 값이 같아도 인덱스가 다르면 서로 다른 원소임

# number = [-1, 1, -1, 1]인 경우
# idx = 0, jdx = 3 → kdx는 range(4, 4)이므로 실행 X
# idx = 3 → jdx는 range(4, 4)이므로 실행 X
#         → kdx는 반복문에 진입조차 하지 않음
# idx는 총 4번 반복하지만 합을 계산하는 idx는 0, 1뿐임

# 시간 복잡도: O(N^3)
# 알고리즘 유형: 완전탐색, 조합
