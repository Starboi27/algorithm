def solution(arr1, arr2):
    result = [[] for i in range(len(arr1))]

    for a in range(len(arr1)):
        for b in range(len(arr1[0])):
            result[a].append(arr1[a][b] + arr2[a][b])

    return result


print(solution([[1, 2], [2, 3]], [[3, 4], [5, 6]]))

# 2차원 행렬의 행 개수는 len(arr), 열 개수는 len(arr[0])으로 구한다.
