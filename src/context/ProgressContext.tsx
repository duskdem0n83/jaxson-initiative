import {
  createContext,
  useCallback,
  useContext,
  useMemo,
  useState,
  type ReactNode,
} from 'react';
import type { ActivityResult, ProgressState } from '@/types';
import {
  loadProgress,
  masterSightWord,
  recordActivity,
  saveProgress,
} from '@/lib/progress';

interface ProgressContextValue {
  progress: ProgressState;
  completeActivity: (result: ActivityResult) => void;
  markWordMastered: (wordId: string) => void;
}

const ProgressContext = createContext<ProgressContextValue | null>(null);

export function ProgressProvider({ children }: { children: ReactNode }) {
  const [progress, setProgress] = useState<ProgressState>(loadProgress);

  const completeActivity = useCallback((result: ActivityResult) => {
    setProgress((prev) => {
      const next = recordActivity(prev, result);
      saveProgress(next);
      return next;
    });
  }, []);

  const markWordMastered = useCallback((wordId: string) => {
    setProgress((prev) => {
      const next = masterSightWord(prev, wordId);
      saveProgress(next);
      return next;
    });
  }, []);

  const value = useMemo(
    () => ({ progress, completeActivity, markWordMastered }),
    [progress, completeActivity, markWordMastered]
  );

  return (
    <ProgressContext.Provider value={value}>{children}</ProgressContext.Provider>
  );
}

export function useProgress(): ProgressContextValue {
  const ctx = useContext(ProgressContext);
  if (!ctx) throw new Error('useProgress must be used within ProgressProvider');
  return ctx;
}
