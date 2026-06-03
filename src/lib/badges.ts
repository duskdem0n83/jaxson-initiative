import type { ActivityResult, ProgressState } from '@/types';

export function evaluateBadges(
  progress: ProgressState,
  latest?: ActivityResult
): string[] {
  const earned = new Set(progress.badges);

  const countingResults = progress.results.filter((r) => r.activityId === 'counting');
  const lastCounting = latest?.activityId === 'counting' ? latest : countingResults.at(-1);
  if (lastCounting && lastCounting.correct / lastCounting.total >= 0.9) {
    earned.add('counter-star');
  }

  if (progress.masteredSightWords.length >= 25) {
    earned.add('word-wizard');
  }

  return [...earned];
}
