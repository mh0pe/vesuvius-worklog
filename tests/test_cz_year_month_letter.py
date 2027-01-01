"""Unit tests for the year.month.revisionLetter Commitizen version scheme."""
from __future__ import annotations

import importlib.util
import os
from pathlib import Path
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
_MODULE_PATH = ROOT / "tools" / "cz_year_month_letter.py"
_SPEC = importlib.util.spec_from_file_location("cz_year_month_letter", _MODULE_PATH)
assert _SPEC is not None and _SPEC.loader is not None
_MOD = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MOD)

YearMonthLetterScheme = _MOD.YearMonthLetterScheme
InvalidVersion = _MOD.InvalidVersion
_int_to_rev = _MOD._int_to_rev
_rev_to_int = _MOD._rev_to_int


class TestYearMonthLetterScheme(unittest.TestCase):
    def test_rev_bijection(self):
        self.assertEqual(_rev_to_int("a"), 1)
        self.assertEqual(_rev_to_int("z"), 26)
        self.assertEqual(_rev_to_int("aa"), 27)
        self.assertEqual(_rev_to_int("az"), 52)
        self.assertEqual(_rev_to_int("ba"), 53)
        for n in (1, 2, 26, 27, 52, 53, 702, 703):
            self.assertEqual(_rev_to_int(_int_to_rev(n)), n)
        with self.assertRaises(InvalidVersion):
            _rev_to_int("")
        with self.assertRaises(InvalidVersion):
            _rev_to_int("A")
        with self.assertRaises(ValueError):
            _int_to_rev(0)

    def test_parse_properties_and_invalid(self):
        v = YearMonthLetterScheme("2027.01.a")
        self.assertEqual(str(v), "2027.1.a")
        self.assertEqual(repr(v), "YearMonthLetterScheme('2027.1.a')")
        self.assertIs(v.scheme, YearMonthLetterScheme)
        self.assertEqual(v.release, (2027, 1, 1))
        self.assertEqual((v.major, v.minor, v.micro), (2027, 1, 1))
        self.assertFalse(v.is_prerelease)
        self.assertIsNone(v.prerelease)
        self.assertEqual(v.public, "2027.1.a")
        self.assertIsNone(v.local)

        v_prefixed = YearMonthLetterScheme("v2027.12.ab")
        self.assertEqual(str(v_prefixed), "2027.12.ab")
        self.assertEqual(v_prefixed.release, (2027, 12, 28))

        for bad in ("", "0.1.0", "2027.0.a", "2027.13.a", "2027.1.A", "2027.1.1", "27.1.a"):
            with self.assertRaises(InvalidVersion):
                YearMonthLetterScheme(bad)

    def test_ordering_and_non_comparable(self):
        a = YearMonthLetterScheme("2027.1.a")
        b = YearMonthLetterScheme("2027.1.b")
        aa = YearMonthLetterScheme("2027.1.aa")
        nxt = YearMonthLetterScheme("2027.2.a")
        self.assertEqual(a, YearMonthLetterScheme("2027.01.a"))
        self.assertNotEqual(a, b)
        self.assertTrue(a < b < aa < nxt)
        self.assertTrue(a <= b <= aa <= nxt)
        self.assertTrue(nxt > aa > b > a)
        self.assertTrue(nxt >= aa >= b >= a)
        self.assertIs(a.__eq__("2027.1.a"), NotImplemented)
        self.assertIs(a.__ne__("2027.1.a"), NotImplemented)
        self.assertIs(a.__lt__("2027.1.a"), NotImplemented)
        self.assertIs(a.__le__("2027.1.a"), NotImplemented)
        self.assertIs(a.__gt__("2027.1.a"), NotImplemented)
        self.assertIs(a.__ge__("2027.1.a"), NotImplemented)

    def test_bump_rollover_and_increment(self):
        v = YearMonthLetterScheme("2027.1.z")
        with patch.dict(os.environ, {"CZ_CALVER_DATE": "2027-01"}):
            self.assertEqual(str(v.bump("PATCH")), "2027.1.aa")
            self.assertEqual(str(v.bump("MINOR")), "2027.1.aa")
            self.assertEqual(str(v.bump("MAJOR")), "2027.1.aa")

        with patch.dict(os.environ, {"CZ_CALVER_DATE": "2026-12"}):
            self.assertEqual(str(v.bump("PATCH")), "2027.1.aa")

        with patch.dict(os.environ, {"CZ_CALVER_DATE": "2027.2"}):
            self.assertEqual(str(v.bump("PATCH")), "2027.2.a")

        with patch.dict(os.environ, {"CZ_CALVER_DATE": "bad-date"}):
            with self.assertRaises(ValueError):
                v.bump()

        env_no_override = {k: val for k, val in os.environ.items() if k != "CZ_CALVER_DATE"}
        with patch.dict(os.environ, env_no_override, clear=True):
            bumped_live = v.bump()
            self.assertGreater(bumped_live, v)

    def test_parser_single_named_group(self):
        self.assertEqual(list(YearMonthLetterScheme.parser.groupindex.keys()), ["version"])


if __name__ == "__main__":
    unittest.main()
