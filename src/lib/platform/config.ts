/** Jaxson Initiative Platform — client configuration */
export const platformConfig = {
  name: import.meta.env.VITE_PLATFORM_NAME ?? 'Jaxson Initiative Platform',
  apiBaseUrl: import.meta.env.VITE_PLATFORM_API_URL ?? 'http://localhost:3001',
  apiVersion: 'v1',
} as const;

export function platformApiUrl(path: string): string {
  const base = platformConfig.apiBaseUrl.replace(/\/$/, '');
  const p = path.startsWith('/') ? path : `/${path}`;
  return `${base}${p}`;
}
