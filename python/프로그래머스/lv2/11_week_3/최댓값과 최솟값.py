def solution(s):
    ss = s.split()

    min_ss = float("inf")
    max_ss = float("-inf")

    for v in ss:
        min_ss = min(min_ss, int(v))
        max_ss = max(max_ss, int(v))

    return f"{str(min_ss)} {str(max_ss)}"


if __name__ == "__main__":
    answer = solution("-1 -2 -3 -4")
    print(answer)

# split을 기억하지 복습은 필요없음
# 공백을 기준으로 리스트 추가
