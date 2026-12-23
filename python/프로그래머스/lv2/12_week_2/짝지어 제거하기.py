def solution(s):
    arr = list(s)
    stack = []

    while arr:
        now = arr.pop()
        if not stack or now != stack[-1]:
            stack.append(now)
        else:
            stack.pop()

    return 1 if len(stack) == 0 else 0


print(solution("baabaa"))
print(solution("cdcd"))
