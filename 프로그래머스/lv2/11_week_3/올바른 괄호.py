def solution(s):
    stack = []

    for val in s:
        if not stack and val == ")":
            return False
        if val == "(":
            stack.append(val)
        elif val == ")":
            stack.pop()

    if not stack:
        return True

    return False


print(solution(")()("))

# 복습 필요 stack을 이용해서 풀어보기
