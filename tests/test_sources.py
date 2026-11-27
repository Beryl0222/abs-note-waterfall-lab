"""检查离线资料的格式、引用和业务时点。"""
from pathlib import Path
import unittest

from inspect_inputs import read_table


DATA = Path(__file__).resolve().parents[1] / "data"
FIELDS = {
    'tranches': ['series', 'deal', 'rank', 'opening', 'coupon', 'notes'],
    'period_controls': ['period', 'cutoff', 'record', 'trigger_limit', 'reserve_target', 'fixed_fee'],
    'servicer': ['entry', 'period', 'loan', 'known', 'state', 'loan_balance', 'principal', 'interest', 'recovery', 'revises'],
    'receipts': ['id', 'entry', 'at', 'kind', 'amount'],
    'note_registry': ['trade', 'series', 'from_holder', 'holder', 'trade_utc', 'registered', 'units'],
    'payouts': ['id', 'period', 'series', 'holder', 'kind', 'purpose', 'at', 'instruction', 'amount'],
}


class InputBundleTest(unittest.TestCase):
    def test_csv_contract(self):
        self.assertEqual({p.stem for p in DATA.glob("*.csv")}, set(FIELDS))
        for name, expected in FIELDS.items():
            with self.subTest(table=name):
                fields, rows = read_table(DATA, name)
                self.assertEqual(fields, expected)
                self.assertTrue(rows)
                self.assertTrue(all(None not in row and None not in row.values() for row in rows))

    def test_related_source_records(self):
        _, records = read_table(DATA, 'note_registry')
        positions = {row['trade']: row for row in records}
        _, records = read_table(DATA, 'period_controls')
        windows = {row['period']: row for row in records}
        _, records = read_table(DATA, 'servicer')
        reports = {row['entry']: row for row in records}
        _, records = read_table(DATA, 'payouts')
        payouts = {row['id']: row for row in records}
        self.assertLess(positions['T1a']['registered'], windows['P1']['record'])
        self.assertGreater(positions['T1b']['registered'], windows['P1']['record'])
        self.assertGreater(reports['E7']['known'], payouts['P02']['at'])
        self.assertLess(payouts['P03']['at'], reports['E7']['known'])
        self.assertLess(reports['E7']['known'], payouts['P04']['at'])


if __name__ == "__main__":
    unittest.main()
