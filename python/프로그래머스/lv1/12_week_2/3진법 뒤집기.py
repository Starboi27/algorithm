def solution(n):

    t = ""
    while n:
        t += str(n % 3)
        n //= 3

    u = 0
    cnt = 0
    for val in t[::-1]:
        u += int(val) * (3**cnt)
        cnt += 1

    print(u)


print(solution(45))
print(solution(125))

# 복습
# N진수를 10진수로 바꾸는 공식 Σ(aᵢ × Nⁱ)
# 코드로 표현해보셈
