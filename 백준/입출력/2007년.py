n, m = map(int, input().split())

month = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
days = ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"]

solve = sum(month[:n]) + m
solve2 = solve % 7

result = days[solve2]

print(result)

# 복습
"""
왜 이전 달의 일수를 합산해야 할까?
왜 7로 나눈 나머지를 사용할까?
"""
