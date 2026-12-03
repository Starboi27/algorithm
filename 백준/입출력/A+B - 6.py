import sys

sys.stdin = open(r"C:\Users\dlckd\알고리즘\백준\입출력\input.txt", "r")

t = int(input())

for tc in range(1, t + 1):
    arr = list(input().strip())

    print(int(arr[0]) + int(arr[-1]))

# split의 기능을 써보자 복습
