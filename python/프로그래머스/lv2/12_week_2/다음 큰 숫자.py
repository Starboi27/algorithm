def solution(n):
    num = n
    binary = ""
    while n:
        binary += str(n % 2)
        n //= 2

    a = binary.count("1")

    while True:
        num += 1
        temp = num
        binary_b = ""
        while temp:
            binary_b += str(temp % 2)
            temp //= 2
        b = binary_b.count("1")

        if a == b:
            return num


print(solution(78))
print(solution(15))

# 복습
# 2진수 과정에서 num 값이 0이 되므로 temp 변수를 사용해 원본 값 유지
