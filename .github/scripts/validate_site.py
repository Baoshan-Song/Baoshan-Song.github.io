"""Check rendered research pages and their internal destinations after Jekyll builds."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import sys

SITE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('_site')
VIDEO_IDS = re.findall(r'^- id: [\"\']?([A-Za-z0-9_-]{11})[\"\']?\s*$', Path('_data/videos.yml').read_text(), re.MULTILINE)
assert VIDEO_IDS and len(VIDEO_IDS) == len(set(VIDEO_IDS)), 'Missing or duplicate source video IDs'


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links, self.ids, self.classes, self.video_ids = [], [], [], []
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        self.classes.extend(attrs.get('class', '').split())
        if tag == 'a' and 'href' in attrs:
            self.links.append(attrs['href'])
        if 'data-video-id' in attrs:
            self.video_ids.append(attrs['data-video-id'])


def destination(path):
    relative = unquote(path).lstrip('/')
    file = SITE / relative
    if file.is_dir():
        return file / 'index.html'
    # GitHub Pages serves generated .html files through extensionless URLs.
    if not file.suffix and file.with_suffix('.html').is_file():
        return file.with_suffix('.html')
    return file


for route in ('videos', 'open-source', 'publications'):
    file = SITE / route / 'index.html'
    assert file.is_file(), f'Missing page: {route}'
    page = Page(file)
    assert len(page.ids) == len(set(page.ids)), f'Duplicate IDs: {route}'
    for required in ('/videos/', '/open-source/', '/publications/'):
        assert any(urlsplit(link).path == required for link in page.links), (route, required)
    for link in page.links:
        assert link.strip(), f'Empty link on {route}'
        url = urlsplit(link)
        if url.scheme in ('mailto', 'tel') or (url.netloc and url.netloc != 'baoshan-song.github.io'):
            continue
        target = destination(url.path) if url.path.startswith('/') else file if not url.path else file.parent / url.path
        assert target.is_file(), f'Broken internal link on {route}: {link}'
        if url.fragment and url.path.startswith('/videos'):
            assert unquote(url.fragment) in Page(target).ids, f'Broken video deep link: {link}'
    if route == 'videos':
        assert len(page.video_ids) == len(set(page.video_ids)) == len(VIDEO_IDS)
        assert set(page.video_ids) == set(VIDEO_IDS), 'Rendered videos differ from source data'
        assert all(re.fullmatch(r'[A-Za-z0-9_-]{11}', video) for video in page.video_ids)
        assert {'tutorials', 'talks', 'demos'} <= set(page.ids)
    if route == 'open-source':
        assert page.classes.count('resource-card') == 4
    if route == 'publications':
        assert page.classes.count('publication-card') == len(list(Path('_publications').glob('*.md')))
        assert {'manuscripts', 'conferences', 'preprints'} <= set(page.ids)
        assert 'Initialization-Free LEO Doppler Positioning' in file.read_text()
        assert 'Skip the Calibration Dance: Targetless Multi-Eye Hand-Eye Calibration from Routine Robot Motion' in file.read_text()
print(f'Verified research pages, {len(VIDEO_IDS)} videos, 4 projects, all publications, and internal links.')
