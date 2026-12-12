"""Run from the repository root with python tools/test_notes.py."""
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit

BASE = 'https://www.oom.fyi/'


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.canonical = None
        self.headings = 0
        self.feed(Path(path, 'index.html').read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == 'a':
            self.links.append(attr['href'])
        if tag == 'link' and attr.get('rel') == 'canonical':
            self.canonical = attr['href']
        if tag == 'h1':
            self.headings += 1


class Notes(unittest.TestCase):
    def test_latest_is_readable_without_javascript(self):
        home = Page('.')
        articles = [a for a in home.links if a.startswith('notes/') and a != 'notes/']
        self.assertTrue(articles, 'No direct article link on the home page')
        article = Page(articles[0])
        self.assertEqual(article.canonical, BASE + articles[0])
        self.assertEqual(article.headings, 1)
        self.assertIn(BASE + 'notes/', [urljoin(BASE + articles[0], a) for a in article.links])


    def test_archive_matches_pages_and_sitemap(self):
        paths = {p.parent.as_posix() + '/' for p in Path('notes').glob('*/index.html')}
        self.assertTrue(paths)
        self.assertTrue(Path('notes/index.html').is_file(), 'Missing notes archive')
        archive = Page('notes')
        self.assertEqual(archive.canonical, BASE + 'notes/')
        self.assertEqual(archive.headings, 1)
        targets = {urljoin(BASE + 'notes/', a) for a in archive.links}
        self.assertEqual({BASE + p for p in paths}, {u for u in targets if u.startswith(BASE + 'notes/')})
        sitemap = {node.text for node in ET.parse('sitemap.xml').findall('.//{*}loc')}
        for path in paths | {'notes/'}:
            self.assertIn(BASE + path, sitemap)
            self.assertEqual(Page(path).canonical, BASE + path)
            for link in Page(path).links:
                url = urljoin(BASE + path, link)
                if url.startswith(BASE):
                    local = Path(urlsplit(url).path.lstrip('/'))
                    self.assertTrue(local.is_file() or (local / 'index.html').is_file(), url)


if __name__ == '__main__':
    unittest.main()
