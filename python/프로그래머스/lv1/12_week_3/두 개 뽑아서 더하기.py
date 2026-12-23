def solution(numbers):
    numbers.sort()
    new_numbers = []

    for idx in range(len(numbers)):
        for jdx in range(idx + 1, len(numbers)):
            if numbers[idx] + numbers[jdx] not in new_numbers:
                new_numbers.append(numbers[idx] + numbers[jdx])

    new_numbers.sort()
    return new_numbers


print(solution([5, 0, 2, 7]))
print(solution([2, 1, 3, 4, 1]))
