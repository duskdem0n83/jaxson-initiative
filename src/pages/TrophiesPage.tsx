import { Layout } from '@/components/Layout';
import { BADGES } from '@/content/badges';
import { useProgress } from '@/context/ProgressContext';

export function TrophiesPage() {
  const { progress } = useProgress();

  return (
    <Layout title="My Trophies">
      <p className="page-subtitle">Earn badges by practicing!</p>
      <div className="badge-grid">
        {BADGES.map((badge) => {
          const earned = progress.badges.includes(badge.id);
          return (
            <div
              key={badge.id}
              className={`badge-item ${earned ? 'earned' : ''}`}
              aria-label={`${badge.title}${earned ? ', earned' : ', locked'}`}
            >
              <div className="emoji" aria-hidden="true">
                {badge.emoji}
              </div>
              <strong>{badge.title}</strong>
              <p style={{ fontSize: '0.85rem', margin: '0.35rem 0 0', color: 'var(--color-muted)' }}>
                {badge.description}
              </p>
            </div>
          );
        })}
      </div>
    </Layout>
  );
}
