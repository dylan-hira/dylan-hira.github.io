"""Set URL-dependent metadata before publishing; no runtime/build dependency.

Usage: python tools/configure.py --url YOUR_CONFIRMED_HTTPS_SITE_URL
Or set site_url in site-config.json, then run without arguments.
"""
from pathlib import Path
from urllib.parse import urlsplit
from html import escape
import argparse
import json
import re

ROOT = Path(__file__).resolve().parents[1]

def configure(value=None):
    config = json.loads((ROOT / 'site-config.json').read_text(encoding='utf-8'))
    url = (value if value is not None else config['site_url']).strip().rstrip('/')
    parsed = urlsplit(url)
    if (parsed.scheme != 'https' or not parsed.hostname or parsed.query or parsed.fragment
            or parsed.username or parsed.password or any(c.isspace() for c in url)
            or parsed.path.endswith('.html')):
        raise ValueError('Supply the confirmed HTTPS site base URL, including any repository subpath, with no query, fragment, credentials, or HTML filename.')
    for page in [ROOT / 'index.html', ROOT / 'about.html', *sorted((ROOT / 'projects').glob('*.html'))]:
        relative = page.relative_to(ROOT).as_posix()
        canonical = url + '/' + ('' if relative == 'index.html' else relative)
        metadata = '\n'.join([
            '<!-- SITE_URL_START -->',
            f'<link rel="canonical" href="{escape(canonical, quote=True)}">',
            f'<meta property="og:url" content="{escape(canonical, quote=True)}">',
            f'<meta property="og:image" content="{escape(url, quote=True)}/assets/social-card.png">',
            '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
            '<meta property="og:image:alt" content="Dylan Hira. Analytics for product and business decisions.">',
            f'<meta name="twitter:image" content="{escape(url, quote=True)}/assets/social-card.png">',
            '<meta name="twitter:image:alt" content="Dylan Hira. Analytics for product and business decisions.">',
            '<!-- SITE_URL_END -->',
        ])
        html = page.read_text(encoding='utf-8')
        html, count = re.subn(r'<!-- SITE_URL_START -->.*?<!-- SITE_URL_END -->', lambda _: metadata, html, flags=re.S)
        if count != 1:
            raise ValueError(f'Missing or duplicate URL metadata markers in {relative}')
        page.write_text(html, encoding='utf-8')
    not_found = ROOT / '404.html'
    html = not_found.read_text(encoding='utf-8')
    html = re.sub(r'(id="home-link" href=")[^"]*(")', lambda m: m[1] + escape(parsed.path.rstrip('/') + '/', quote=True) + m[2], html)
    not_found.write_text(html, encoding='utf-8')
    routes = ['', 'about.html', 'projects/staymatch.html', 'projects/filmslate.html', 'projects/hm-pricing.html', 'projects/mlb-payroll.html', 'projects/nba-injuries.html']
    entries = ''.join(f'  <url><loc>{escape(url + "/" + route)}</loc></url>\n' for route in routes)
    (ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + entries + '</urlset>\n', encoding='utf-8')
    (ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {url}/sitemap.xml\n', encoding='utf-8')
    config['site_url'] = url + '/'
    (ROOT / 'site-config.json').write_text(json.dumps(config, indent=2) + '\n', encoding='utf-8')
    print('Configured seven canonical pages, social metadata, sitemap, robots, and 404 recovery for', url + '/')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--url')
    args = parser.parse_args()
    try:
        configure(args.url)
    except ValueError as error:
        parser.error(str(error))
