def solution(s):
    result = ""
    l = len(s)
    if len(s) % 2 != 0:
        result = s[l // 2]
    else:
        result = s[(l // 2) - 1 : (l // 2) + 1]
    return result


print(solution("qwer"))
