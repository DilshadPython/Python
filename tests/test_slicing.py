"""
Unit tests for URL slicing and parsing functions in `slicing/url_slicing.py`.
"""

import unittest
from slicing.url_slicing import demonstrate_url_slicing


class TestURLSlicing(unittest.TestCase):
    """Test suite verifying URL slicing output and domain extraction."""

    def test_default_url_slicing(self) -> None:
        result = demonstrate_url_slicing("http://www.python.org/")
        self.assertEqual(result["original_url"], "http://www.python.org/")
        self.assertEqual(result["reversed_url"], "/gro.nohtyp.www//:ptth")
        self.assertEqual(result["tld_extension"], ".org/")
        self.assertEqual(result["domain_name"], "python.org")

    def test_custom_url_slicing(self) -> None:
        result = demonstrate_url_slicing("https://www.example.com/")
        self.assertEqual(result["domain_name"], "example.com")
        self.assertTrue(result["reversed_url"].startswith("/moc.elpmaxe"))


if __name__ == "__main__":
    unittest.main()
