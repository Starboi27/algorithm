import sys

sys.stdin = open(r"../../input.txt", "r")

def solution(a, b):

    if a > b:
        a, b = b, a

    arr = [i for i in range(a, b+1)]

    return sum(arr)


