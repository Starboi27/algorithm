def solution(t, p):
    number_arr = t
    number = int(p)
    cnt = 0

    for idx in range(len(t)):
        b = number_arr[idx : idx + len(p)]
        if len(b) < len(p):
            break
        elif int(b) <= number:
            cnt += 1

    return cnt


print(solution("3141592", "271"))
print(solution("500220839878", "7"))
print(solution("10203", "15"))
