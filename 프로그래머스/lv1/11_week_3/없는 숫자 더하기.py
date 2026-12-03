def solution(numbers):
    arr = [i for i in range(10)]

    sum_arr = 0
    for i in arr:
        if i not in numbers:
            sum_arr += i
    return sum_arr


print(solution([1, 2, 3, 4, 6, 7, 8, 0]))
