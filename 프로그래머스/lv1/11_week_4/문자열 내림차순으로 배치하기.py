def solution(s):
    word = list(s)
    for i in range(len(word)):
        for j in range(i, len(word) - 1):
            if word[i] < word[j + 1]:
                word[i], word[j + 1] = word[j + 1], word[i]

    return "".join(word)


print(solution("Zbcdefg"))

# a > b == true임 이걸 몰랐음
# 2 번째 for문 시작을 비교한 문자 뒤부터 시작
# 복습
