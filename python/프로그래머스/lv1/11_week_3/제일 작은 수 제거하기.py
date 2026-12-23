def solution(arr):
    if len(arr) == 1:
        return -1

    min_arr = min(arr)

    result = []
    for i in arr:
        if i == min_arr:
            continue
        result.append(i)

    return result


print(solution([4, 3, 2, 1]))
