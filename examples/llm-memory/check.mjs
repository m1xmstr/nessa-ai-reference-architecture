// SPDX-License-Identifier: Apache-2.0
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {test} from 'node:test';
import {runInNewContext} from 'node:vm';

// Exercise the same pure function that ships in the standalone calculator.
const html = readFileSync(new URL('./index.html', import.meta.url), 'utf8');
const fn = html.match(/  function estimate\([\s\S]*?\n  }/)[0];
const run = runInNewContext('(' + fn + ')');
const fixture = [16, 9, 4, 1, 8192, 32, 8, 128, 2];

test('short chat fits', () => {
  assert.deepEqual({...run(fixture)}, {cache:1, total:14, spare:2, maxTokens:24576});
});
test('long chat exceeds the same capacity', () => {
  assert.equal(run([16, 9, 4, 1, 32768, ...fixture.slice(5)]).spare, -1);
});
test('parallel chats share weights but each needs its own cache', () => {
  const r = run([16, 9, 4, 2, 32768, ...fixture.slice(5)]);
  assert.equal(r.total, 21);
  assert.equal(r.maxTokens, 12288);
});
test('doubling head count, width, layers or bytes doubles cache', () => {
  for (let i = 5; i < 9; i++) {
    const scenario = fixture.slice();
    scenario[i] *= 2;
    assert.equal(run(scenario).cache, 2);
  }
});
test('decimal GiB inputs leave no rounding error at the boundary', () => {
  assert.equal(run([16, 9.1, 5.9, ...fixture.slice(3)]).spare, 0);
});
test('heavier weights leave no room for context', () => {
  assert.equal(run([8, ...fixture.slice(1)]).maxTokens, 0);
});
test('one token past the calculated limit is over budget', () => {
  const oneMore = run(fixture).maxTokens + 1;
  assert.ok(run([16, 9, 4, 1, oneMore, ...fixture.slice(5)]).spare < 0);
});
