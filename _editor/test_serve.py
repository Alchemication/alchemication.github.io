import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import serve


class HomepageTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        mock = patch.object(serve, "ROOT", root)
        mock.start()
        self.addCleanup(mock.stop)
        self.page = root / "index.html"
        self.original = '<h1>Name</h1>\n<!-- keep -->\n<p class="intro">Hello</p>'
        self.page.write_text(self.original)
        self.title = dict(field="banner h1 0", before="Name", after="New name")
        self.intro = dict(field="banner p 1", before="Hello", after='<a href="/a/">Hi</a>')

    def test_multiple_edits_preserve_surrounding_html(self):
        self.assertEqual(serve.update_homepage([self.intro, self.title]), 204)
        expected = self.original.replace("Name", "New name").replace("Hello", self.intro["after"])
        self.assertEqual(self.page.read_text(), expected)

    def test_conflict_cancels_whole_save(self):
        for stale in [dict(self.intro, before="Old"), dict(self.intro, field="banner p 9")]:
            self.assertEqual(serve.update_homepage([self.title, stale]), 409)
            self.assertEqual(self.page.read_text(), self.original)

    def test_reject_duplicate_and_unsupported_edits(self):
        for edit in [self.title, dict(self.intro, after="<script></script>"),
                     dict(self.intro, after='<a href="javascript:void(0)">Hi</a>')]:
            self.assertEqual(serve.update_homepage([self.title, edit]), 400)
            self.assertEqual(self.page.read_text(), self.original)
