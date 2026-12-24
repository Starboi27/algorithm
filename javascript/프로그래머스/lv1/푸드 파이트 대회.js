function solution(food) {
  let left = "";

  for (let idx = 1; idx < food.length; idx++) {
    left += String(idx).repeat(food[idx] / 2);
  }
  return left + "0" + [...left].reverse().join("");
}

console.log(solution([1, 3, 4, 6]));

// 복습
// 1. 정수 나눗셈: //는 주석, Math.floor(7 / 2) → 3
// 2. 문자열 반복: "3".repeat(3) → "333" (*는 곱셈)
// 3. 스프레드(...): 하나씩 풀어서 꺼내기, [..."122"] → ["1", "2", "2"]
// 4. 문자열 뒤집기: [...left].reverse().join("")
