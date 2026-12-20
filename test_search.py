import unittest
from urllib.parse import urlparse
from pathlib import Path
from search import search

class Resources(unittest.TestCase):
    def test_links(self):
        rows = search('')
        self.assertGreaterEqual(len(rows), 4)
        self.assertEqual(len(rows),len({r['url'] for r in rows}))
        for r in rows:
            self.assertTrue(urlparse(r['url']).hostname)
            self.assertTrue(r['url'].startswith('https://'))
            self.assertIn(r['url'],Path('README.md').read_text())
            self.assertIn(r,search(r['name'].upper()))
        self.assertFalse(search('missing-resource-0000'))
