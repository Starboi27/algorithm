def solution(price, money, count):
    pay = 0
    for i in range(1, count + 1):
        pay = pay + (price * i)

    result = pay - money

    if money > pay:
        return 0

    return result


print(solution(3, 20, 4))
