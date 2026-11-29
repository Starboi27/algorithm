def solution(s):
    stack = []
    for v in s:
        if v == "(":
            stack.append(v)
        elif v == ")":
            if not stack:
                return False
            stack.pop()

    return len(stack) == 0


print(solution("()()"))

# 복습 필요 stack을 이용해서 풀어보기
