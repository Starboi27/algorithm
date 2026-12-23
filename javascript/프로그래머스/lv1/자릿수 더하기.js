function solution(n) {
  const str = String(n);
  const list = [];

  let sum = 0;
  for (let idx = 0; idx < str.length; idx++) {
    sum += Number(str[idx]);
  }

  // [실행] 버튼을 누르면 출력 값을 볼 수 있습니다.
  return sum;
}

console.log(solution(123));
