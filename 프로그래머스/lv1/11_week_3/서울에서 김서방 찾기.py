def solution(seoul):
    for idx in range(len(seoul)):
        if seoul[idx].lower() == "kim":
            return f"김서방은 {idx}에 있다"


print(solution(["Jane", "Kim"]))
