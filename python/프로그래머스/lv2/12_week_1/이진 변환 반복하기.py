def solution(s):
    binary_arr = list(s)
    new_binary_arr = ""
    new_arr = []

    cnt_repeat = 0
    cnt_binary = 0

    while 1:
        cnt_repeat += 1
        for idx in range(len(binary_arr)):
            if binary_arr[idx] == "1":
                new_arr.append("1")
            else:
                cnt_binary += 1

        number = len(new_arr)
        b = ""
        while number:
            b += str(number % 2)
            number //= 2

        binary_arr = b[::-1]
        new_arr = []

        if len(binary_arr) == 1:
            break

    return [cnt_repeat, cnt_binary]


print(solution("110010101001"))
print(solution("01110"))
print(solution("1111111"))

# [이진 변환 반복하기 - 복습]

# 1. 10진수 → 2진수 변환
# % 2로 나머지를 구하고 문자열에 이어 붙인다.
# //= 2로 몫을 기존 변수에 저장한다.
# 나머지는 낮은 자릿수부터 저장되므로 [::-1]로 뒤집는다.

# 2. 무한 반복 주의
# number // 2는 계산만 하고 변수의 값은 변경하지 않는다.
# number //= 2는 계산 결과를 변수에 저장한다.
# number -= number // 2는 1에 도달하면 값이 변하지 않는다.

# 3. continue와 break
# continue: 현재 반복을 건너뛰고 다음 반복을 실행한다.
# break: 현재 반복문을 종료한다.

# 4. 중첩 반복문 구조
# 외부 while문: 이진 변환 결과가 "1"이 될 때까지 반복
# 내부 while문 1: 모든 문자를 검사하고 0 제거
# 내부 while문 2: 남은 1의 개수를 2진수로 변환
# 모든 문자 검사가 끝난 후 이진 변환을 수행해야 한다.

# 5. pop() 시간 복잡도
# pop(0): 나머지 요소를 앞으로 이동시키므로 O(N)
# pop(): 마지막 요소만 제거하므로 평균 O(1)
# 반복해서 pop(0)을 사용하면 전체 O(N²)
# 반복해서 pop()을 사용하면 전체 O(N)
# 요소의 순서가 중요하지 않다면 pop()을 사용한다.

# 6. 종료 조건
# while binary != ["1"]로 반복문 진입 전에 검사한다.

# 7. 카운트 변수 구분
# number: 현재 문자열의 1의 개수
# cnt_binary: 제거한 0의 누적 개수
# cnt_change: 이진 변환을 수행한 횟수

# 8. 불필요한 자료구조 제거
# 개수만 필요하다면 별도의 리스트를 만들 필요가 없다.
