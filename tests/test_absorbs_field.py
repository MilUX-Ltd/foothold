"""The absorbs field (decision X1): a pack page may list the Alexandria notes it absorbs.

The gate ignores frontmatter fields it does not know, so absorbs is allowed on any page type.
What tools/check.py holds it to is its shape: a list of note ids such as bid-0001.
"""

import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
for folder in (HERE, HERE.parent / "tools"):
    if str(folder) not in sys.path:
        sys.path.insert(0, str(folder))

import check  # noqa: E402

PAGE = "foothold/template/Intelligence/Some Page.md"


class AbsorbsField(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def failures(self, frontmatter, path=PAGE):
        page = self.repo / path
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(f"---\n{frontmatter}\n---\n\n# Page\n", encoding="utf-8")
        found = []
        check.check_absorbs(self.repo, [path], found.append)
        return found

    def test_page_without_the_field_passes(self):
        self.assertEqual(self.failures("type: reference"), [])

    def test_inline_list_of_ids_passes(self):
        self.assertEqual(self.failures("type: reference\nabsorbs: [bid-0001, bid-0006]"), [])

    def test_dash_list_and_quoted_ids_pass(self):
        self.assertEqual(
            self.failures('type: guide\nabsorbs:\n  - kna-0001\n  - "kna-0004"\nstatus: live'), [])

    def test_any_page_type_and_any_template_page_passes(self):
        for page_type in ("programme", "framework", "guide", "anything-at-all"):
            with self.subTest(page_type=page_type):
                self.assertEqual(self.failures(f"type: {page_type}\nabsorbs: [cas-0003]"), [])
        self.assertEqual(
            self.failures("absorbs: [cas-0011]", path="foothold/template/Knowledge/rules.md"), [])

    def test_a_single_value_that_is_not_a_list_fails(self):
        found = self.failures("type: reference\nabsorbs: bid-0001")
        self.assertEqual(len(found), 1, found)
        self.assertIn(PAGE, found[0])
        self.assertIn("list", found[0])

    def test_an_empty_field_fails(self):
        for value in ("absorbs:", "absorbs: []"):
            with self.subTest(value=value):
                self.assertEqual(len(self.failures(f"type: reference\n{value}")), 1)

    def test_an_id_of_the_wrong_shape_fails(self):
        for bad in ("bid-001", "BID-0001", "bid0001", "bids-0001", "bid-00011", "bid-0001x",
                    "[[bid-0001]]", "bi-0001"):
            with self.subTest(bad=bad):
                found = self.failures(f"type: reference\nabsorbs: [bid-0002, {bad}]")
                self.assertEqual(len(found), 1, found)
                self.assertIn(bad, found[0])

    def test_files_outside_the_template_are_not_read(self):
        path = "docs/notes.md"
        self.assertEqual(self.failures("absorbs: nonsense", path=path), [])


if __name__ == "__main__":
    unittest.main()
