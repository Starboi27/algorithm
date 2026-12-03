def solution(s):
    words = s.split(" ")

    new_words = []
    for word in words:
        if word == "":
            new_words.append("")
            continue
        new_words.append(word[0].upper() + word[1:].lower())

    return " ".join(new_words)


print(solution("3people  unFollowed me"))

# 1. split(" ")은 공백을 기준으로 문자열을 분리한다.
#    "hello  world" → ["hello", "", "world"]
#
# 2. 연속된 공백 사이에는 문자가 없으므로 빈 문자열("")이 생성된다.
#    ""  : 아무 문자도 없는 빈 문자열 (길이 0)
#    " " : 공백이 한 개 있는 문자열 (길이 1)
#
# 3. 빈 문자열에는 0번 인덱스가 존재하지 않는다.
#    따라서 word[0]에 접근하면 IndexError가 발생한다.
#
# 4. 빈 문자열은 별도로 예외 처리하여 리스트에 그대로 추가한다.
#
# 5. " ".join()은 리스트의 각 요소 사이에 공백을 삽입한다.
#    ["Hello", "", "World"] → "Hello  World"
#    이를 통해 원본 문자열의 공백 개수를 유지할 수 있다.
#
# 6. split()은 연속된 공백을 무시하므로 이 문제에서는
#    split(" ")을 사용해야 한다.
