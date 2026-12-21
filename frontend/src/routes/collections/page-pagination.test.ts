import { describe, expect, it } from 'vitest';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, resolve } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));

describe('collections page pagination', () => {
	it('keeps the total collection count from the API for pagination', () => {
		const source = readFileSync(resolve(here, '+page.svelte'), 'utf8');

		// The total count comes from the paginated API response.
		expect(source).toMatch(/count\s*=\s*data\.props\.count/);

		// The total must not be replaced with the length of the current page,
		// otherwise pagination collapses to a single page.
		expect(source).not.toMatch(/count\s*=\s*collections\.length/);
	});
});
