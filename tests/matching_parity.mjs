import { match, sequential } from '../docs/matching.mjs';
import { readFileSync } from 'node:fs';
const cases = JSON.parse(readFileSync(0, 'utf8'));
process.stdout.write(JSON.stringify(cases.map(c => c.mode === 'sequential' ? sequential(c.scores) : match(c.scores, c.threshold))));
