const assert = require('node:assert/strict');
const test = require('node:test');
const money = require('../public/money.js');

test('renminbi values retain their amount, zero and decimal precision', () => {
  assert.equal(money.format('12.3456', 'CNY'), '¥12.35');
  assert.equal(money.format(0, 'RMB'), '¥0.00');
  assert.equal(money.format(0.000123, 'CNY', 6), '¥0.000123');
});

test('foreign or unspecified units are never relabelled as renminbi', () => {
  for (const currency of ['USD', 'USDT', 'EUR', '', undefined]) {
    assert.equal(money.amount(10, currency), null);
    assert.equal(money.format(10, currency), '—');
  }
});

test('missing or malformed amounts remain unknown instead of becoming zero', () => {
  for (const value of [null, undefined, '', ' ', true, {}, NaN, Infinity, '1oops']) {
    assert.equal(money.format(value, 'CNY', 2, 'unknown'), 'unknown');
  }
});
