import sys

sys.stdin = open(r"C:\Users\dlckd\알고리즘\SWEA\D2\input.txt", "r")


def DFS():
    dict = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while stack:
        row, col = stack.pop()

        if node[row][col] == 3:
            return 1

        for dx, dy in dict:
            nx = row + dx
            ny = col + dy

            if 0 <= nx < n and 0 <= ny < n:
                if node[nx][ny] != 1 and not visited[nx][ny]:
                    visited[nx][ny] = True
                    stack.append((nx, ny))
    return 0

t = int(input())

for tc in range(1, t + 1):
    n = int(input())

    node = [list(map(int, input().strip())) for _ in range(n)]
    visited = [[False] * n for _ in range(n)]
    stack = []

    for i in range(n):
        for j in range(n):
            if node[i][j] == 2:
                row = i
                col = j
                stack.append((row, col))
                visited[row][col] = True

    result = DFS()



    print(result)


