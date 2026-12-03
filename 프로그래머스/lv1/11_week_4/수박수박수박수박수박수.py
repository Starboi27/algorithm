def solution(n):
    word_len = n

    if word_len % 2 == 0:
        return "수박" * (word_len // 2)
    else:
        return "수박" * (word_len // 2) + "수"


print(solution(5))

# 반복되는 패턴을 발견하면 최소 반복 단위를 찾고, 몫과 나머지를 활용하여 구현하자.
# 복습
