const solution = (a, b) => {
  let result = 0;

  if (a > b) {
    const temp = b; // 큰 값
    b = a;
    a = temp;
  }

  for (let idx = a; idx <= b; idx++) {
    result = result + idx;
  }

  return result;
};

console.log(solution(3, 5));
console.log(solution(3, 3));
console.log(solution(5, 3));

// 복습
// [a, b] = [b, a] js에서도 임시 변수 없이 교환 가능
