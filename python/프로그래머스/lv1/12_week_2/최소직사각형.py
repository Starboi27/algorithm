def solution(sizes):
    w = []
    h = []

    for idx in range(len(sizes)):
        if sizes[idx][0] < sizes[idx][-1]:
            h.append(sizes[idx][0])
            w.append(sizes[idx][-1])
        else:
            h.append(sizes[idx][-1])
            w.append(sizes[idx][0])

    w.sort()
    h.sort(reverse=1)

    return w[-1] * h[0]


print(solution([[60, 50], [30, 70], [60, 30], [80, 40]]))
print(solution([[10, 7], [12, 3], [8, 15], [14, 7], [5, 15]]))

# 복습
# 가로보다 세로가 크면 두 값을 바꿔줌
# 최대, 최소만 구하면 되는 거니 max(), min 사용
