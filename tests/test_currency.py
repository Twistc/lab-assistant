import copy
import io
import json
import unittest
from unittest.mock import patch

from custom_providers import query_balance
from intelligence.config import DEFAULTS
from intelligence.router import call_metrics


class RenminbiTests(unittest.TestCase):
    def balance(self, rows):
        body = {'is_available': True, 'balance_infos': rows}
        with patch('custom_providers.urllib.request.urlopen', return_value=io.BytesIO(json.dumps(body).encode())):
            return query_balance('https://api.deepseek.com', 'fixture-key')

    def test_provider_prefers_actual_cny_and_exposes_expected_balance_field(self):
        result = self.balance([{'currency': 'USD', 'total_balance': '3'},
                               {'currency': 'CNY', 'total_balance': '21.50'}])
        self.assertEqual(result['currency'], 'CNY')
        self.assertEqual(result['remaining'], 21.5)
        self.assertEqual(result['balance'], 21.5)

    def test_foreign_balance_keeps_units_and_absent_balance_is_not_zero(self):
        result = self.balance([{'currency': 'USD', 'total_balance': '3'}])
        self.assertEqual((result['remaining'], result['currency']), (3, 'USD'))
        self.assertIsNone(self.balance([])['remaining'])

    def test_legacy_foreign_prices_cannot_become_cny_costs(self):
        config = copy.deepcopy(DEFAULTS)
        config['fast'].update(input_price=1, output_price=2, currency='USD')
        route = {'selected': 'fast'}
        usage = {'input': 1000000, 'output': 1000000}
        self.assertIsNone(call_metrics(route, usage, 1, config)['cost'])
        config['fast']['currency'] = 'CNY'
        result = call_metrics(route, usage, 1, config)
        self.assertEqual((result['cost'], result['currency']), (3, 'CNY'))
        self.assertEqual(call_metrics(route, {}, 0, config, cached=True)['currency'], 'CNY')


if __name__ == '__main__':
    unittest.main()
