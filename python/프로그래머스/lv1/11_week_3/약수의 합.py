def solution(n):

    arr = [i for i in range(1, n + 1)]
    result = 0
    for val in arr:
        if n % val == 0:
            result += val

    return result


if __name__ == "__main__":
    answer = solution(12)
    print(answer)
