import { Layout } from '@/components/Layout';
import { useProgress } from '@/context/ProgressContext';

export function DashboardPage() {
  const { progress } = useProgress();
  const recent = [...progress.results].reverse().slice(0, 5);

  return (
    <Layout title="My Progress">
      <div className="dashboard-stat">
        <span>Total XP</span>
        <strong>{progress.xp}</strong>
      </div>
      <div className="dashboard-stat">
        <span>Day streak</span>
        <strong>{progress.streakDays}</strong>
      </div>
      <div className="dashboard-stat">
        <span>Sight words mastered</span>
        <strong>
          {progress.masteredSightWords.length} / 20
        </strong>
      </div>
      <div className="dashboard-stat">
        <span>Badges</span>
        <strong>{progress.badges.length}</strong>
      </div>
      <h3 style={{ marginTop: '1.5rem' }}>Recent activities</h3>
      {recent.length === 0 ? (
        <p className="page-subtitle">Play a game to see results here!</p>
      ) : (
        <ul style={{ listStyle: 'none', padding: 0 }}>
          {recent.map((r, i) => (
            <li key={`${r.completedAt}-${i}`} className="dashboard-stat">
              <span>{r.activityId}</span>
              <strong>
                {'⭐'.repeat(r.stars)} — {r.score}%
              </strong>
            </li>
          ))}
        </ul>
      )}
    </Layout>
  );
}
