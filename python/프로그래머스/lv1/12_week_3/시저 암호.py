def solution(s, n):
    words = ""
    for val in s:
        if ord(val) == 32:
            words += " "
        elif val.isupper():
            words += chr((ord(val) - ord("A") + n) % 26 + ord("A"))
        elif val.islower():
            words += chr((ord(val) - ord("a") + n) % 26 + ord("a"))

    return words


print(solution("AB", 1))
print(solution("z", 1))
print(solution("a B z", 4))

# 복습
# ord(val) - ord('a') : 'a'에서 몇 칸 떨어졌는지 (0~25)
# % 26                : 26칸을 넘으면 처음으로 돌림 (결과는 0~25)
# + ord('a')          : 칸 번호를 다시 문자 코드로 바꿈
