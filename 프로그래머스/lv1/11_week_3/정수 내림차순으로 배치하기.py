def solution(n):
    arr = []
    for i in str(n):
        arr.append(str(i))

    arr.sort(reverse=True)

    result = "".join(arr)

    return int(result)


if __name__ == "__main__":
    answer = solution(118372)
    print(answer)
