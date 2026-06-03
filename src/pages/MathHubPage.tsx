import { Link } from 'react-router-dom';
import { Layout } from '@/components/Layout';

export function MathHubPage() {
  return (
    <Layout title="Math World">
      <p className="page-subtitle">Pick a game to play!</p>
      <div className="card-grid">
        <Link to="/math/counting" className="domain-card">
          <span className="emoji" aria-hidden="true">
            🍎
          </span>
          <div>
            <div className="label">Counting Fun</div>
            <div className="hint">Count objects 1–10</div>
          </div>
        </Link>
        <Link to="/math/addition" className="domain-card">
          <span className="emoji" aria-hidden="true">
            ➕
          </span>
          <div>
            <div className="label">Addition Stars</div>
            <div className="hint">Add numbers up to 5</div>
          </div>
        </Link>
      </div>
    </Layout>
  );
}
