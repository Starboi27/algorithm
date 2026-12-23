def solution(arr):
    avg = 0
    for i in arr:
        avg += i

    answer = avg / len(arr)
    return answer

if __name__ == "__main__":
    answer = solution([1, 2, 3, 4])
    print(answer)