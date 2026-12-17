function solution(n) {
  let num = 0;
  while (true) {
    result = num.filter(n % 2);

    if (n < 0) {
      break;
    }
  }

  return result;
}

console.log(solution(12));
