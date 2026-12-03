def solution(s):
    words = list(s)

    for i in range(len(words)):
        for j in range(i, len(words) - 1):
            if words[i] < words[j + 1]:
                words[i], words[j + 1] = words[j + 1], words[i]

    return "".join(words)


print(solution("Zbcdefg"))
# a > b == true임 이걸 몰랐음
# i번 부터 시작을 이해해보기
# 복습
