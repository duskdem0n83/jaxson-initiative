import { Link } from 'react-router-dom';
import type { ActivityResult } from '@/types';

export function ActivityComplete({
  result,
  backTo,
  backLabel,
}: {
  result: ActivityResult;
  backTo: string;
  backLabel: string;
}) {
  const starDisplay = '⭐'.repeat(result.stars) + '☆'.repeat(3 - result.stars);

  return (
    <div className="activity-panel">
      <p className="stars-row" aria-label={`${result.stars} out of 3 stars`}>
        {starDisplay}
      </p>
      <p style={{ fontSize: '1.25rem', fontWeight: 800 }}>Great job!</p>
      <p>
        You got {result.correct} of {result.total} ({result.score}%)
      </p>
      <div className="link-row" style={{ justifyContent: 'center' }}>
        <Link to={backTo} className="btn-primary">
          {backLabel}
        </Link>
        <Link to="/" className="btn-secondary">
          Home
        </Link>
      </div>
    </div>
  );
}
