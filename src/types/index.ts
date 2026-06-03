export type SkillDomain = 'math' | 'literacy' | 'speech' | 'comprehension';

export interface LearnerProfile {
  id: string;
  displayName: string;
  createdAt: string;
}

export interface ActivityResult {
  activityId: string;
  domain: SkillDomain;
  stars: 0 | 1 | 2 | 3;
  score: number;
  correct: number;
  total: number;
  completedAt: string;
}

export interface ProgressState {
  learner: LearnerProfile;
  xp: number;
  streakDays: number;
  lastSessionDate: string | null;
  results: ActivityResult[];
  masteredSightWords: string[];
  badges: string[];
  placement: null;
}

export interface SightWord {
  id: string;
  word: string;
  sentence: string;
}

export interface BadgeDefinition {
  id: string;
  title: string;
  description: string;
  emoji: string;
}
