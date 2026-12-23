def solution(s):
    dis = [-1 for idx in range(len(s))]

    for idx in range(len(s) - 1, -1, -1):
        cnt = 0
        for jdx in range(idx - 1, -1, -1):
            cnt += 1

            if s[idx] == s[jdx]:
                dis[idx] = cnt
                break

    return dis


print(solution("banana"))
print(solution("foobar"))
