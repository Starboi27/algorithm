def solution(arr1, arr2):
    print(len(arr1), len(arr2))
    arr = [[] for _ in range(len(arr1))]
    for i in range(len(arr1)):
        for j in range(len(arr1[0])):
            arr[i].append(arr1[i][j] + arr2[i][j])

    return arr


print(solution([[1], [2]], [[3], [4]]))

# 2차원 행렬의 행 개수는 len(arr), 열 개수는 len(arr[0])으로 구한다.
