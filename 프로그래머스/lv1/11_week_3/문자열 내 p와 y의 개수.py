def solution(s):
    solve = s.lower()

    if solve.count("p") == solve.count("y"):
        return True

    return False


print(solution("pPoooyY"))
