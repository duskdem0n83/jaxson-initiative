import { useState } from 'react';
import { Layout } from '@/components/Layout';
import { useProgress } from '@/context/ProgressContext';
import { SIGHT_WORDS } from '@/content/sightWords';

export function SightWordsPage() {
  const { progress, markWordMastered } = useProgress();
  const [index, setIndex] = useState(0);
  const word = SIGHT_WORDS[index];
  const mastered = progress.masteredSightWords.includes(word.id);

  const next = () => setIndex((i) => (i + 1) % SIGHT_WORDS.length);

  return (
    <Layout title="Sight Words">
      <p className="page-subtitle">
        {progress.masteredSightWords.length} of {SIGHT_WORDS.length} mastered
      </p>
      <div className="activity-panel">
        <p className="flashcard-word">{word.word}</p>
        <p className="flashcard-sentence">{word.sentence}</p>
        {mastered ? (
          <p style={{ color: 'var(--color-success)', fontWeight: 800 }}>You know this word!</p>
        ) : (
          <button
            type="button"
            className="btn-accent"
            onClick={() => markWordMastered(word.id)}
          >
            I got it!
          </button>
        )}
        <div className="link-row" style={{ justifyContent: 'center', marginTop: '1.25rem' }}>
          <button type="button" className="btn-secondary" onClick={next}>
            Next word
          </button>
        </div>
      </div>
      <ul style={{ listStyle: 'none', padding: 0, marginTop: '1rem' }}>
        {SIGHT_WORDS.map((w) => (
          <li
            key={w.id}
            style={{
              padding: '0.35rem 0',
              color: progress.masteredSightWords.includes(w.id)
                ? 'var(--color-success)'
                : 'var(--color-muted)',
            }}
          >
            {progress.masteredSightWords.includes(w.id) ? '✓' : '○'} {w.word}
          </li>
        ))}
      </ul>
    </Layout>
  );
}
