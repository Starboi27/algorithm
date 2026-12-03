import sys

sys.stdin = open(r"C:\Users\dlckd\알고리즘\SWEA\D2\input.txt", "r")


def BFS(s, g):
    visited[s] = True
    queue.append(s)

    while queue:
        here = queue.pop(0)

        for next in node[here]:
            if not visited[next]:
                visited[next] = True
                queue.append(next)
                distance[next] = distance[here] + 1

    return distance[g]


t = int(input())

for tc in range(1, t + 1):
    v, m = list(map(int, input().split()))

    visited = [False for _ in range(v + 1)]
    node = [[] for _ in range(v + 1)]
    distance = [0 for _ in range(v + 1)]
    queue = []

    for _ in range(m):
        start, end = map(int, input().split())
        node[start].append(end)
        node[end].append(start)

    s, g = map(int, input().split())

    result = BFS(s, g)

    print(f"#{tc} {result}")
