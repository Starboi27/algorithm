def solution(n, m):

    n_num = 0
    m_num = 0

    for i in range(1, n + 1):
        # 최대공약수 구하는 로직
        if n % i == 0 and m % i == 0:
            n_num = i

    for j in range(1, n * m + 1):
        if j % n == 0 and j % m == 0:
            m_num = j
            break

    return [n_num, m_num]


print(solution(3, 12))

# 약수: 주어진 수를 나누어떨어지게 하는 수
# 배수: 주어진 수에 자연수를 곱해서 만들어지는 수
# 공약수: 두 수의 공통 약수
# 공배수: 두 수의 공통 배수
