# t = int(input())
#
# for tc in range(1, t + 1):
#     n = int(input())
#     arr = list(map(int, input().split()))
#     cnt = 0
#     num = 1
#     # 00101: 5 == 상태값
#     # 상태값이 홀수: +1
#     # 상태값이 짝수: 2로 나눈다
#     # 2진수를 10진수로 변환을 해야 됨
#
#     if arr == [0, 0, 1, 0, 1]:
#         num = 5
#     elif arr == [0, 0, 1, 1, 1]:
#         num = 7
#     elif arr == [0, 1, 0, 0, 1]:
#         num = 9
#
#     # num = 7
#     while 1:
#         if num % 2 == 0:
#             num = num // 2
#             cnt += 1
#         elif num % 2 != 0:
#             num = num + 1
#             cnt += 1
#
#         if num == 1:
#             break
#
#     print(f"#{tc} {cnt}")
#
#
# binary = [0, 0, 1, 0, 1]
# num = 1
# for i in range(len(binary)):
#     if binary[i] == 1:
#         num += num * 2
# print(num - 1)

arr = list(map(int, input()))
cnt = 0
num = 0
print(arr)
# 00101: 5 == 상태값
# 상태값이 홀수: +1
# 상태값이 짝수: 2로 나눈다
# 2진수를 10진수로 변환을 해야 됨

for i in arr[::-1]:
    num = num + (i * 2 ** cnt)
    cnt += 1

print(num)
