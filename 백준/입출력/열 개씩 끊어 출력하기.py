import sys

sys.stdin = open(r"C:\Users\dlckd\알고리즘\백준\입출력\input.txt", "r")

n = input()

cnt = 0
word_list = []
for i in n:
    cnt += 1
    word_list.append(i)

    if cnt % 10 == 0:
        print("".join(word_list))
        word_list = []
        cnt = 0

print("".join(word_list))

# while로 간단하게 풀어보기 복습
