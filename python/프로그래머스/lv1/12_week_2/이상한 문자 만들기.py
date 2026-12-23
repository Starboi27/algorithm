def solution(s):
    words = s.split(" ")
    new_words = []

    for idx in range(len(words)):
        if idx > 0:
            new_words.append(" ")
        cnt = 0

        for jdx in words[idx]:
            cnt += 1
            if cnt % 2 != 0:
                new_words.append(jdx.upper())
                continue
            else:
                new_words.append(jdx.lower())

    return "".join(new_words)


print(solution("try hello world"))

# 복습
# 1회에 공백이 들어 올 수 있음 if idx > 0을 해줘 방지
