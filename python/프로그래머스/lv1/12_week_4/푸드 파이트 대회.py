def solution(food):
    left = ""
    for idx in range(1, len(food)):
        left += str(idx) * (food[idx] // 2)
    right = left[::-1]
    result = left + "0" + right

    return result


print(solution([1, 3, 4, 6]))
print(solution([1, 7, 1, 2]))

# 복습
# 1. food의 인덱스 = 음식 번호, 값 = 음식 개수 (food[3] = 6 → 3번 음식이 6개)
# 2. food[0]은 항상 물이라 건너뛰고 1번부터 센다, 물은 가운데 "0"으로 한 번만
# 3. 두 명이 똑같이 나눠 먹는다 → 한 사람 몫은 개수 // 2, 남는 1개는 버린다
# 4. 배치의 숫자는 개수가 아니라 음식 번호 (333 = 3번 음식이 3개)
# 5. 양 끝에서 가운데로 먹으니 오른쪽은 왼쪽을 뒤집은 것 → left + "0" + left[::-1]
