import { Link } from 'react-router-dom';
import { Layout } from '@/components/Layout';
import { useProgress } from '@/context/ProgressContext';

export function HomePage() {
  const { progress } = useProgress();

  return (
    <Layout title={`Hi, ${progress.learner.displayName}!`}>
      <p className="page-subtitle">Ready for a quick learning adventure?</p>
      <div className="card-grid">
        <Link to="/math" className="domain-card" aria-label="Math World">
          <span className="emoji" aria-hidden="true">
            🔢
          </span>
          <div>
            <div className="label">Math World</div>
            <div className="hint">Counting and addition</div>
          </div>
        </Link>
        <Link to="/reading" className="domain-card" aria-label="Reading World">
          <span className="emoji" aria-hidden="true">
            📚
          </span>
          <div>
            <div className="label">Reading World</div>
            <div className="hint">Sight words practice</div>
          </div>
        </Link>
        <Link to="/trophies" className="domain-card" aria-label="My Trophies">
          <span className="emoji" aria-hidden="true">
            🏆
          </span>
          <div>
            <div className="label">My Trophies</div>
            <div className="hint">{progress.badges.length} badges earned</div>
          </div>
        </Link>
      </div>
      <div className="link-row">
        <Link to="/dashboard" className="btn-primary">
          View my progress
        </Link>
      </div>
    </Layout>
  );
}
