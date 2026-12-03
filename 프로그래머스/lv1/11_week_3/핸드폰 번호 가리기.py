def solution(phone_number):
    l = len(phone_number)

    first = phone_number[: l - 4]
    end = phone_number[l - 4 :]

    return "*" * len(first) + end
    # 문자열로 리턴


print(solution("01033334444"))
