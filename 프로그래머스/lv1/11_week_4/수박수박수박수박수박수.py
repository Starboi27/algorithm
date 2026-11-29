def solution(n):
    word = "수박"

    if n % 2 == 0:
        return word * (n // 2)
    elif n % 2 != 0:
        return word * (n // 2) + "수"


print(solution(1))

# 반복되는 패턴을 발견하면 최소 반복 단위를 찾고, 몫과 나머지를 활용하여 구현하자.
# 복습
