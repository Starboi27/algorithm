def solution(x):
    x_sum = 0
    for i in str(x):
        x_sum += int(i)

    if x % x_sum == 0:
        return True

    return False


if __name__ == "__main__":
    answer = solution(18)


    print(answer)
