import { describe, expect, it } from 'vitest';
import { platformApiUrl, platformConfig } from './config';

describe('platformConfig', () => {
  it('has default platform name', () => {
    expect(platformConfig.name).toContain('Jaxson');
  });

  it('builds API URLs', () => {
    expect(platformApiUrl('/v1/progress/learner-1')).toMatch(/\/v1\/progress\/learner-1$/);
  });
});
