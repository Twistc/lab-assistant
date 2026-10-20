/* Display only amounts explicitly denominated in renminbi. No rate lookup. */
(function (root) {
  'use strict';
  function isCny(currency) {
    return ['CNY', 'RMB'].includes(String(currency || '').trim().toUpperCase());
  }
  function amount(value, currency) {
    if (!isCny(currency) || !['number', 'string'].includes(typeof value)
        || (typeof value === 'string' && !value.trim())) return null;
    const result = Number(value);
    return Number.isFinite(result) ? result : null;
  }
  function format(value, currency, digits = 2, unavailable = '—') {
    const result = amount(value, currency);
    return result === null ? unavailable : '¥' + result.toFixed(digits);
  }
  const api = {isCny, amount, format};
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.LabMoney = api;
})(typeof window !== 'undefined' ? window : globalThis);
