import sys

sys.stdin = open(r"C:\Users\dlckd\알고리즘\SWEA\D2\input.txt", "r")


def BFS(s, g):
    visited[s] = True
    dist[s] = 0
    queue.append(s)

    while queue:
        here = queue.pop(0)

        for next in node[here]:
            if not visited[next]:
                visited[next] = True
                queue.append(next)
                dist[next] = dist[here] + 1

    if dist[g] == 0:
        return 0
    else:
        return 1




t = int(input())

for tc in range(1, t + 1):
    v, m = map(int, input().split())

    node = [[] for _ in range(v + 1)]
    visited = [False for _ in range(v + 1)]
    dist = [0 for _ in range(v + 1)]
    queue = []

    for _ in range(m):
        start, end = map(int, input().split())

        node[start].append(end)

    s, g = map(int, input().split())

    result = BFS(s, g)

    print(f"#{tc} {result}")