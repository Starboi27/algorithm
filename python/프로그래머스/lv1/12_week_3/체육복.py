def solution(n, lost, reserve):
    s = n - len((lost))
    lost.sort()
    reserve.sort()

    for idx in range(len(lost)):
        if lost[idx] in reserve:
            s += 1
            continue
        for jdx in range(len(reserve)):
            if reserve[jdx] in lost:
                continue
            elif abs(lost[idx] - reserve[jdx]) == 1:
                s += 1
                reserve.pop(jdx)
                break

    return s


print(solution(5, [2, 4], [1, 3, 5]))
print(solution(5, [2, 4], [3]))
print(solution(3, [3], [1]))

# [복습] 프로그래머스 - 체육복 (그리디)
#

# 3. 도난당했지만 자기 여벌이 있으면 빌리지 않고 출석: s += 1
# 4. 빌려줄 후보도 도난당했으면 continue로 건너뛰기 (pop 하지 않기)
# 5. abs는 절댓값 함수, 뺄셈 전체를 감싸기: abs(a - b) == 1
# 6. 빌려준 학생은 reserve에서 pop (한 명에게만 빌려줄 수 있음)
# 7. range(len(리스트))는 처음 길이로 고정
#    → 반복 중에 pop하면 IndexError 위험, pop했다면 바로 break
# 8. 런타임 에러 = 실행 중 오류로 멈춤, 시간 초과와는 다름
# 9. 그리디인 이유: 앞번호의 여벌은 뒤 학생들이 못 쓰므로 먼저 써도 손해가 없음
