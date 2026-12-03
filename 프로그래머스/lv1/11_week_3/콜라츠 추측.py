def solution(num):
    result = num
    cnt = 0
    while 1:
        if cnt >= 500:
            return -1

        if result == 1:
            return cnt

        if result % 2 ==0:
            result = result  // 2
            cnt += 1
        else:
            result = (result * 3) + 1
            cnt += 1







print(solution(3))
