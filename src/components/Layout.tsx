import { Link, useLocation, useNavigate } from 'react-router-dom';
import type { ReactNode } from 'react';
import { platformConfig } from '@/lib/platform/config';

export function Layout({
  title,
  children,
}: {
  title: string;
  children: ReactNode;
}) {
  const navigate = useNavigate();
  const location = useLocation();
  const showBack = location.pathname !== '/';

  return (
    <div className="app-layout">
      <header className="app-header">
        {showBack ? (
          <button
            type="button"
            className="back-btn"
            aria-label="Go back"
            onClick={() => navigate(-1)}
          >
            ←
          </button>
        ) : (
          <span aria-hidden="true" style={{ width: 48 }} />
        )}
        <div style={{ flex: 1, minWidth: 0 }}>
          <h1 style={{ margin: 0, fontSize: '1.2rem' }}>Jaxson Initiative</h1>
          <p
            className="platform-tagline"
            style={{ margin: 0, fontSize: '0.75rem', color: 'var(--color-muted)', fontWeight: 600 }}
          >
            {platformConfig.name}
          </p>
        </div>
        <Link to="/dashboard" className="btn-secondary" style={{ padding: '0.5rem 0.75rem', fontSize: '0.9rem' }}>
          Stats
        </Link>
      </header>
      <h2 className="page-title">{title}</h2>
      {children}
    </div>
  );
}
