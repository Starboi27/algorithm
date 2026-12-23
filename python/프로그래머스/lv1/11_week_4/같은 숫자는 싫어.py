def solution(arr):
    new_arr = []

    for idx in range(len(arr)):
        if not new_arr or arr[idx] != arr[idx - 1]:
            new_arr.append(arr[idx])

    return new_arr


print(solution([4, 4, 4, 3, 3]))

# 연속된 중복 값을 제거하는 문제이므로 전체 리스트를 비교할 필요가 없슨
# 현재 값과 이전 값을 비교하면 됨
