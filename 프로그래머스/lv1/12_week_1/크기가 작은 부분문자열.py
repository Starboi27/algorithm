def solution(t, p):
    cnt = 0
    for i in range(len(t)):
        num = t[i : len(p) + i]
        if len(num) != len(p):
            break
        if int(p) >= int(num):
            cnt += 1
    return cnt


print(solution("3141592", "271"))
print(solution("500220839878", "7"))
print(solution("10203", "15"))
