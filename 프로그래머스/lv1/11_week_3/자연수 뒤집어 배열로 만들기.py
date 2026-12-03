def solution(n):
    val = str(n)
    ans = []
    for i in val[::-1]:
        ans.append(int(i))
    return ans

if __name__ == '__main__':
    answer = solution(12345)
    print(answer)