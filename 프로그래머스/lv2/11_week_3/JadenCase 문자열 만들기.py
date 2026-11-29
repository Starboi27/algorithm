def solution(s):
    answer = s.split(" ")

    arr = []
    for i in answer:
        if i:
            result = i[0].upper() + i[1:].lower()
        else:
            result = ""

        arr.append(result)

    return str(" ".join(arr))


print(solution("for the last week"))

# 문자열 다루는 복습 필요
