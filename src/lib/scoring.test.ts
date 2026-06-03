import { describe, expect, it } from 'vitest';
import { scorePercent, starsFromAccuracy, xpFromStars } from './scoring';

describe('starsFromAccuracy', () => {
  it('returns 3 stars at 90%+', () => {
    expect(starsFromAccuracy(9, 10)).toBe(3);
  });
  it('returns 2 stars at 70%+', () => {
    expect(starsFromAccuracy(7, 10)).toBe(2);
  });
  it('returns 1 star below 70%', () => {
    expect(starsFromAccuracy(5, 10)).toBe(1);
  });
});

describe('xpFromStars', () => {
  it('adds perfect bonus', () => {
    expect(xpFromStars(3, true)).toBe(35);
  });
});

describe('scorePercent', () => {
  it('rounds correctly', () => {
    expect(scorePercent(8, 10)).toBe(80);
  });
});
