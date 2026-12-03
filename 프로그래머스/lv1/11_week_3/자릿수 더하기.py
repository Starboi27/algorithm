def solution(n):
    result = 0
    for i in str(n):
        result += int(i)

    return result

if __name__ == '__main__':
    answer = solution(123)
