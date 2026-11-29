def solution(arr):
    new_arr = []

    for idx in range(len(arr)):
        # if len(new_arr) == 0:
        #     new_arr.append(arr[idx])
        # elif arr[idx] != arr[idx - 1]:
        #     new_arr.append(arr[idx])
        if not new_arr or arr[idx] != arr[idx - 1]:
            new_arr.append(arr[idx])
    # [실행] 버튼을 누르면 출력 값을 볼 수 있습니다.

    return new_arr


print(solution([1, 1, 3, 3, 0, 1, 1]))

# 연속된 중복 값을 제거하는 문제이므로 전체 리스트를 비교할 필요가 없슨
# 현재 값과 이전 값을 비교하면 됨
