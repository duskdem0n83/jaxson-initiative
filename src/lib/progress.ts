import type { ActivityResult, ProgressState } from '@/types';
import { evaluateBadges } from './badges';
import { syncProgress } from './platform/client';
import { xpFromStars } from './scoring';

const STORAGE_KEY = 'jaxson-progress';

function defaultProgress(): ProgressState {
  return {
    learner: {
      id: 'learner-1',
      displayName: 'Explorer',
      createdAt: new Date().toISOString(),
    },
    xp: 0,
    streakDays: 0,
    lastSessionDate: null,
    results: [],
    masteredSightWords: [],
    badges: [],
    placement: null,
  };
}

export function loadProgress(): ProgressState {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return defaultProgress();
    return { ...defaultProgress(), ...JSON.parse(raw) } as ProgressState;
  } catch {
    return defaultProgress();
  }
}

function todayKey(): string {
  return new Date().toISOString().slice(0, 10);
}

function updateStreak(progress: ProgressState): ProgressState {
  const today = todayKey();
  if (progress.lastSessionDate === today) return progress;

  const yesterday = new Date();
  yesterday.setDate(yesterday.getDate() - 1);
  const yesterdayKey = yesterday.toISOString().slice(0, 10);

  let streak = 1;
  if (progress.lastSessionDate === yesterdayKey) {
    streak = progress.streakDays + 1;
  }

  return { ...progress, streakDays: streak, lastSessionDate: today };
}

export function recordActivity(
  progress: ProgressState,
  result: ActivityResult
): ProgressState {
  let next: ProgressState = {
    ...progress,
    results: [...progress.results, result].slice(-50),
    xp: progress.xp + xpFromStars(result.stars, result.correct === result.total),
  };
  next = updateStreak(next);
  const badges = evaluateBadges(next, result);
  return { ...next, badges };
}

export function masterSightWord(progress: ProgressState, wordId: string): ProgressState {
  if (progress.masteredSightWords.includes(wordId)) return progress;
  const next = {
    ...progress,
    masteredSightWords: [...progress.masteredSightWords, wordId],
  };
  return { ...next, badges: evaluateBadges(next) };
}

export function saveProgress(progress: ProgressState): void {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(progress));
  void syncProgress(progress);
}
