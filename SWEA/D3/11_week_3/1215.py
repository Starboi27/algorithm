import sys

sys.stdin = open(r"C:\Users\dlckd\알고리즘\SWEA\D3\input.txt", "r")

t = 1

for tc in range(1, t + 1):
    n = int(input())
    text_arr = [list(input().strip()) for _ in range(8)]
    cnt = 0
    for i in range(8):
        word_col = []

        for j in range(8 - n + 1):
            word_row = text_arr[i][j : j + n]
        for k in range(8):
            word_col.append(text_arr[k][i])

            if word_row == word_row[::-1]:
                cnt += 1
            if word_col == word_col[::-1]:
                cnt += 1

        print(text_arr)
