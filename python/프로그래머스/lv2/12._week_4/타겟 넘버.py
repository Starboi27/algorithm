def solution(numbers, target):
    cnt = 0
    idx, total = 0, 0
    stack = [(idx, total)]

    while stack:
        idx, total = stack.pop()

        if idx == len(numbers):
            if total == target:
                cnt += 1

        else:
            stack.append((idx + 1, total - numbers[idx]))
            stack.append((idx + 1, total + numbers[idx]))

    return cnt


print(solution([1, 1, 1, 1, 1], 3))

# 복습
# 1. DFS를 쓰는 이유: 숫자마다 +/-를 정해야 하고, 끝까지 골라야 답인지 알 수 있어서 모든 경우를 확인한다.
# 2. 상태는 (idx, total): idx는 지금까지 쓴 숫자 개수, total은 지금까지의 합이다.
# 6. idx == len(numbers): 모든 숫자에 +/-를 붙였다는 뜻이고, 이때만 total과 target을 비교한다.
# 7. append를 2번 하는 이유: 선택지가 +, - 두 개라서 둘 다 확인해야 한다.
