export function starsFromAccuracy(correct: number, total: number): 0 | 1 | 2 | 3 {
  if (total === 0) return 0;
  const pct = (correct / total) * 100;
  if (pct >= 90) return 3;
  if (pct >= 70) return 2;
  return 1;
}

export function xpFromStars(stars: 0 | 1 | 2 | 3, perfectBonus = false): number {
  const base = stars * 10;
  return base + (perfectBonus && stars === 3 ? 5 : 0);
}

export function scorePercent(correct: number, total: number): number {
  if (total === 0) return 0;
  return Math.round((correct / total) * 100);
}
