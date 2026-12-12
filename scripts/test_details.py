"""Regression tests for package documentation rendering."""

import unittest
from pathlib import Path

from details import markdown


class MarkdownTests(unittest.TestCase):
    def test_table(self):
        html = markdown('| Register | Input |\n| --- | ---: |\n| `R0` | **EV** |')
        self.assertIn('<table>', html)
        self.assertIn('<thead>', html)
        self.assertIn('<tbody>', html)
        self.assertIn('<td><code>R0</code></td>', html)
        self.assertIn('<td style="text-align:right"><strong>EV</strong></td>', html)

    def test_headings_and_code(self):
        html = markdown('# Title\n\n## Section\n\n```text\nLBL A\nRTN\n```')
        self.assertIn('<h3>Title</h3>', html)
        self.assertIn('<h4>Section</h4>', html)
        self.assertIn('<pre><code class="language-text">LBL A\nRTN\n</code></pre>', html)

    def test_unsafe_html_and_links(self):
        html = markdown('<script>alert(1)</script>\n\n[x](javascript:alert%281%29)')
        self.assertNotIn('<script>', html)
        self.assertNotIn('href="javascript:', html)
        self.assertIn('&lt;script&gt;', html)

    def test_published_documentation_tables(self):
        root = Path(__file__).resolve().parents[1]
        source = (root / 'packages/exposure-value-adjustment/1.0.0/README.md').read_text(encoding='utf-8')
        html = markdown(source)
        self.assertEqual(html.count('<table>'), 2)
        self.assertIn('<td>R0</td>', html)


if __name__ == '__main__':
    unittest.main()
