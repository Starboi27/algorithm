def solution(n):

    ternary = ""
    while n > 0:
        ternary += str(n % 3)
        n //= 3

    num = 0
    cnt = 0
    for val in ternary[::-1]:
        num += int(val) * (3**cnt)
        cnt += 1

    return num


print(solution(45))
print(solution(125))

# 복습
# N진수를 10진수로 바꾸는 공식 Σ(aᵢ × Nⁱ)
# 코드로 표현해보셈
