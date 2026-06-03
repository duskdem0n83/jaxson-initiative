import { useCallback, useMemo, useState } from 'react';
import { Layout } from '@/components/Layout';
import { ActivityComplete } from '@/components/ActivityComplete';
import { useProgress } from '@/context/ProgressContext';
import { scorePercent, starsFromAccuracy } from '@/lib/scoring';
import type { ActivityResult } from '@/types';

const ROUNDS = 10;
const OBJECTS = ['🍎', '⭐', '🐶', '🌸', '🎈'];

function randomTarget(): number {
  return Math.floor(Math.random() * 10) + 1;
}

function buildChoices(target: number): number[] {
  const set = new Set<number>([target]);
  while (set.size < 3) {
    const n = Math.floor(Math.random() * 10) + 1;
    set.add(n);
  }
  return [...set].sort(() => Math.random() - 0.5);
}

export function CountingPage() {
  const { completeActivity } = useProgress();
  const [round, setRound] = useState(0);
  const [correct, setCorrect] = useState(0);
  const [target, setTarget] = useState(randomTarget);
  const [choices, setChoices] = useState(() => buildChoices(target));
  const [feedback, setFeedback] = useState<'idle' | 'correct' | 'wrong'>('idle');
  const [finished, setFinished] = useState<ActivityResult | null>(null);
  const objectEmoji = useMemo(() => OBJECTS[round % OBJECTS.length], [round]);

  const advance = useCallback(
    (correctCount: number) => {
      const nextRound = round + 1;
      if (nextRound >= ROUNDS) {
        const result: ActivityResult = {
          activityId: 'counting',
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
      const t = randomTarget();
      setRound(nextRound);
      setTarget(t);
      setChoices(buildChoices(t));
      setFeedback('idle');
    },
    [round, completeActivity]
  );

  const handleChoice = (n: number) => {
    if (feedback !== 'idle') return;
    const isCorrect = n === target;
    const newCorrect = isCorrect ? correct + 1 : correct;
    if (isCorrect) setCorrect(newCorrect);
    setFeedback(isCorrect ? 'correct' : 'wrong');
    window.setTimeout(() => advance(newCorrect), 800);
  };

  if (finished) {
    return (
      <Layout title="Counting Fun">
        <ActivityComplete result={finished} backTo="/math" backLabel="More math" />
      </Layout>
    );
  }

  return (
    <Layout title="Counting Fun">
      <div className="progress-dots" aria-hidden="true">
        {Array.from({ length: ROUNDS }, (_, i) => (
          <span key={i} className={`dot ${i < round ? 'done' : ''} ${i === round ? 'active' : ''}`} />
        ))}
      </div>
      <div className="activity-panel">
        <p>How many do you see?</p>
        <div className="object-grid" aria-hidden="true">
          {Array.from({ length: target }, (_, i) => (
            <span key={i}>{objectEmoji}</span>
          ))}
        </div>
        <div className="choice-grid">
          {choices.map((n) => (
            <button
              key={n}
              type="button"
              className={`choice-btn ${feedback !== 'idle' && n === target ? 'correct' : ''}`}
              aria-label={`Answer ${n}`}
              onClick={() => handleChoice(n)}
              disabled={feedback !== 'idle'}
            >
              {n}
            </button>
          ))}
        </div>
        {feedback === 'correct' && <p style={{ color: 'var(--color-success)', fontWeight: 800 }}>Yes!</p>}
        {feedback === 'wrong' && (
          <p style={{ color: '#991b1b', fontWeight: 800 }}>Try the next one!</p>
        )}
      </div>
    </Layout>
  );
}
