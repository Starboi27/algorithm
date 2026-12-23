def solution(left, right):
    arr = [i for i in range(left, right + 1)]

    result = 0
    while arr:
        num = arr.pop(0)
        cnt = 0

        for i in range(1, num + 1):
            if num % i == 0:
                cnt += 1

        if cnt % 2 == 0:
            result += num
        else:
            result -= num

    return result


print(solution(13, 17))
print(solution(24, 27))
