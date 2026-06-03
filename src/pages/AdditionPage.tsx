import { useCallback, useState } from 'react';
import { Layout } from '@/components/Layout';
import { ActivityComplete } from '@/components/ActivityComplete';
import { useProgress } from '@/context/ProgressContext';
import { scorePercent, starsFromAccuracy } from '@/lib/scoring';
import type { ActivityResult } from '@/types';

const ROUNDS = 8;

function randomProblem(): { a: number; b: number; sum: number } {
  const a = Math.floor(Math.random() * 6);
  const b = Math.floor(Math.random() * (6 - a));
  return { a, b, sum: a + b };
}

function buildChoices(sum: number): number[] {
  const set = new Set<number>([sum]);
  while (set.size < 3) {
    set.add(Math.floor(Math.random() * 11));
  }
  return [...set].sort(() => Math.random() - 0.5);
}

export function AdditionPage() {
  const { completeActivity } = useProgress();
  const [round, setRound] = useState(0);
  const [correct, setCorrect] = useState(0);
  const [problem, setProblem] = useState(randomProblem);
  const [choices, setChoices] = useState(() => buildChoices(problem.sum));
  const [feedback, setFeedback] = useState<'idle' | 'answered'>('idle');
  const [finished, setFinished] = useState<ActivityResult | null>(null);

  const advance = useCallback(
    (correctCount: number) => {
      const nextRound = round + 1;
      if (nextRound >= ROUNDS) {
        const result: ActivityResult = {
          activityId: 'addition',
          domain: 'math',
          stars: starsFromAccuracy(correctCount, ROUNDS),
          score: scorePercent(correctCount, ROUNDS),
          correct: correctCount,
          total: ROUNDS,
          completedAt: new Date().toISOString(),
        };
        completeActivity(result);
        setFinished(result);
        return;
      }
      const p = randomProblem();
      setRound(nextRound);
      setProblem(p);
      setChoices(buildChoices(p.sum));
      setFeedback('idle');
    },
    [round, completeActivity]
  );

  const handleChoice = (n: number) => {
    if (feedback !== 'idle') return;
    const newCorrect = n === problem.sum ? correct + 1 : correct;
    if (n === problem.sum) setCorrect(newCorrect);
    setFeedback('answered');
    window.setTimeout(() => advance(newCorrect), 800);
  };

  if (finished) {
    return (
      <Layout title="Addition Stars">
        <ActivityComplete result={finished} backTo="/math" backLabel="More math" />
      </Layout>
    );
  }

  return (
    <Layout title="Addition Stars">
      <div className="progress-dots" aria-hidden="true">
        {Array.from({ length: ROUNDS }, (_, i) => (
          <span key={i} className={`dot ${i < round ? 'done' : ''} ${i === round ? 'active' : ''}`} />
        ))}
      </div>
      <div className="activity-panel">
        <p className="prompt-big">
          {problem.a} + {problem.b} = ?
        </p>
        <div className="choice-grid">
          {choices.map((n) => (
            <button
              key={n}
              type="button"
              className={`choice-btn ${feedback !== 'idle' && n === problem.sum ? 'correct' : ''}`}
              aria-label={`Answer ${n}`}
              onClick={() => handleChoice(n)}
              disabled={feedback !== 'idle'}
            >
              {n}
            </button>
          ))}
        </div>
      </div>
    </Layout>
  );
}
