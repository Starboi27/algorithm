def solution(n):
    root = int(n**0.5)

    if root**2 == n:
        return (1 + root) ** 2
    else:
        return -1


if __name__ == "__main__":
    answer = solution(121)
    print(answer)
