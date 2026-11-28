// Browser port of src/matching.py. Preserve traversal and tie-breaking order.
export function match(scores, threshold = null) {
  const n = scores.length, m = n ? scores[0].length : 0;
  if (scores.some(row => row.length !== m)) throw new Error('ragged matrix');
  if (scores.some(row => row.some(v => !Number.isFinite(v)))) throw new Error('scores must be finite numbers');
  if (threshold !== null && !Number.isFinite(threshold)) throw new Error('threshold must be a finite number');
  if (threshold === null && n !== m) throw new Error('complete assignment requires square matrix');
  if (m > 16 || n > 16) throw new Error('small experiment only: at most 16 rows and columns');
  const memo = new Map();
  function solve(i, used) {
    if (i === n) return {total: 0, pairs: []};
    const key = i * (1 << m) + used;
    if (memo.has(key)) return memo.get(key);
    let best = threshold !== null ? solve(i + 1, used) : null;
    for (let j = 0; j < m; j++) {
      const score = scores[i][j];
      if ((used & (1 << j)) || (threshold !== null && score < threshold)) continue;
      const tail = solve(i + 1, used | (1 << j));
      const total = tail.total + score;
      if (!best || total > best.total || (total === best.total && tail.pairs.length + 1 > best.pairs.length)) {
        best = {total, pairs: [[i, j], ...tail.pairs]};
      }
    }
    memo.set(key, best);
    return best;
  }
  return solve(0, 0);
}

export function sequential(scores) {
  const pairs = Array.from({length: Math.min(scores.length, scores[0]?.length ?? 0)}, (_, i) => [i, i]);
  return {total: pairs.reduce((sum, [i,j]) => sum + scores[i][j], 0), pairs};
}
