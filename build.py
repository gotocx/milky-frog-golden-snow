"""Rebuild the offline HTML and prepare a static site with license notices."""
from base64 import b64encode
from pathlib import Path
import re
from shutil import copyfile

root = Path(__file__).resolve().parent


def inline(match):
    data = (root / 'assets' / match.group(1)).read_bytes()
    return b64encode(data).decode('ascii')


def main():
    template = (root / 'src/template.html').read_text(encoding='utf-8')
    html = re.sub(r'{{asset:assets/([\w.-]+)}}', inline, template)
    if '{{asset:' in html:
        raise ValueError('Unresolved asset in template')
    (root / 'index.html').write_bytes(html.encode('utf-8'))
    site = root / 'dist'
    site.mkdir(exist_ok=True)
    for name in ('index.html', 'LICENSE', 'NOTICE.md', 'OFL.txt'):
        copyfile(root / name, site / name)
    print('Ready: dist/index.html')


if __name__ == '__main__':
    main()
