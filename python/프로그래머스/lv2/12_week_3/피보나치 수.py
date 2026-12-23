def solution(n):
    nums = [0, 1]

    for idx in range(n):
        nums.append(nums[idx] + nums[idx + 1])

    return nums[n] % 1234567


print(solution(3))
print(solution(5))

# 복습
# 피보나치 구현 방법
# 마지막 리턴 조건 확인
