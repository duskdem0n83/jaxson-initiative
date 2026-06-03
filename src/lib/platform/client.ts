import type { ProgressState } from '@/types';
import { platformApiUrl, platformConfig } from './config';

/** Platform API not live in Sprint 1 — stubs preserve call sites for JI-031 */
export async function syncProgress(state: ProgressState): Promise<void> {
  if (!platformConfig.apiBaseUrl) return;
  try {
    await fetch(platformApiUrl(`/v1/progress/${state.learner.id}`), {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(state),
    });
  } catch {
    // MVP: platform API optional; local cache is authoritative until JI-031
  }
}

export async function fetchProgress(learnerId: string): Promise<ProgressState | null> {
  try {
    const res = await fetch(platformApiUrl(`/v1/progress/${learnerId}`));
    if (!res.ok) return null;
    return (await res.json()) as ProgressState;
  } catch {
    return null;
  }
}
