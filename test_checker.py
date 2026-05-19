"""
test_checker.py — Unit tests for checker.py

Run with pytest (recommended):
    pip install pytest
    python -m pytest test_checker.py -v

Or with Python's built-in test runner (no install needed):
    python -m unittest test_checker -v

pytest is a popular testing library. Each function starting with
'test_' is automatically discovered and run.
"""

import unittest
import checker


class TestMinLength(unittest.TestCase):
    def test_exactly_eight_chars(self):
        self.assertTrue(checker.has_min_length("abcdefgh"))

    def test_longer_than_eight(self):
        self.assertTrue(checker.has_min_length("abcdefghij"))

    def test_shorter_than_eight(self):
        self.assertFalse(checker.has_min_length("abc"))

    def test_empty_string(self):
        self.assertFalse(checker.has_min_length(""))


class TestUppercase(unittest.TestCase):
    def test_has_uppercase(self):
        self.assertTrue(checker.has_uppercase("Hello"))

    def test_no_uppercase(self):
        self.assertFalse(checker.has_uppercase("hello"))

    def test_all_uppercase(self):
        self.assertTrue(checker.has_uppercase("HELLO"))


class TestLowercase(unittest.TestCase):
    def test_has_lowercase(self):
        self.assertTrue(checker.has_lowercase("Hello"))

    def test_no_lowercase(self):
        self.assertFalse(checker.has_lowercase("HELLO"))


class TestDigit(unittest.TestCase):
    def test_has_digit(self):
        self.assertTrue(checker.has_digit("abc123"))

    def test_no_digit(self):
        self.assertFalse(checker.has_digit("abcdef"))


class TestSpecialChar(unittest.TestCase):
    def test_has_special(self):
        self.assertTrue(checker.has_special_char("abc!"))

    def test_no_special(self):
        self.assertFalse(checker.has_special_char("abcABC123"))

    def test_various_specials(self):
        for char in "!@#$%^&*":
            with self.subTest(char=char):
                self.assertTrue(checker.has_special_char(f"abc{char}"))


class TestCommonPassword(unittest.TestCase):
    def test_common_password(self):
        self.assertTrue(checker.is_common_password("password"))

    def test_common_case_insensitive(self):
        self.assertTrue(checker.is_common_password("PASSWORD"))

    def test_uncommon_password(self):
        self.assertFalse(checker.is_common_password("xK9!mQr2vLp"))


class TestAnalyzePassword(unittest.TestCase):

    def test_weak_password(self):
        result = checker.analyze_password("abc")
        self.assertEqual(result["strength"], "Weak")
        self.assertLessEqual(result["score"], 2)

    def test_medium_password(self):
        result = checker.analyze_password("Abcdef12")
        self.assertIn(result["strength"], ("Medium", "Strong"))

    def test_strong_password(self):
        result = checker.analyze_password("Str0ng!Pass99")
        self.assertEqual(result["strength"], "Strong")
        self.assertEqual(result["score"], 5)

    def test_common_password_capped_score(self):
        result = checker.analyze_password("password")
        self.assertLessEqual(result["score"], 1)
        self.assertTrue(result["common"])

    def test_tips_not_empty(self):
        result = checker.analyze_password("weak")
        self.assertGreater(len(result["tips"]), 0)

    def test_all_checks_present(self):
        result = checker.analyze_password("Test1234!")
        expected_keys = {"min_length", "uppercase", "lowercase", "digit", "special_char"}
        self.assertEqual(expected_keys, set(result["checks"].keys()))


if __name__ == "__main__":
    unittest.main(verbosity=2)
