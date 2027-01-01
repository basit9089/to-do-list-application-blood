from pathlib import Path
from html import escape

root = Path(__file__).resolve().parents[1]
out = root / 'site'
out.mkdir(exist_ok=True)
title = (root / 'docs' / 'REQUIREMENTS.md').read_text(encoding='utf-8').splitlines()[0].lstrip('# ')
text = (root / 'docs' / 'REQUIREMENTS.md').read_text(encoding='utf-8')
page = '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' + escape(title) + '</title></head><body><main><h1>' + escape(title) + '</h1><p>Project documentation preview. The application is under development.</p><pre style="white-space:pre-wrap">' + escape(text) + '</pre></main></body></html>'
(out / 'index.html').write_text(page, encoding='utf-8')
assert (out / 'index.html').stat().st_size > 100
