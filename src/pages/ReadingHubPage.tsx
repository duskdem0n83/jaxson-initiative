import { Link } from 'react-router-dom';
import { Layout } from '@/components/Layout';

export function ReadingHubPage() {
  return (
    <Layout title="Reading World">
      <p className="page-subtitle">Build your word power!</p>
      <div className="card-grid">
        <Link to="/reading/words" className="domain-card">
          <span className="emoji" aria-hidden="true">
            👀
          </span>
          <div>
            <div className="label">Sight Words</div>
            <div className="hint">Learn high-frequency words</div>
          </div>
        </Link>
      </div>
    </Layout>
  );
}
