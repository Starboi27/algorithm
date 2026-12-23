def solution(absolutes, signs):
    result = 0
    for idx in range(len(absolutes)):
        if signs[idx] == False:
            result -= absolutes[idx]
        else:
            result += absolutes[idx]
    return result


print(solution([1, 2, 3], [False, False, True]))
