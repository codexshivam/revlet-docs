#!/usr/bin/env python3
import os, re, html, json, shutil
from datetime import date

OUT = '_site'
BASE = 'https://codexshivam.github.io/revlet-docs'
TODAY = '2026-12-19'

if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT, exist_ok=True)

CANONICAL_OVERRIDES = {
    'guides/domain-setup.md': 'https://revlet.me/docs/domain-setup/',
    'guides/imap-smtp-configuration.md': 'https://revlet.me/docs/imap-smtp-configuration/',
    'guides/shared-inboxes.md': 'https://revlet.me/docs/shared-inboxes/',
    'guides/group-mails.md': 'https://revlet.me/docs/group-mails/',
    'guides/mail-mcp.md': 'https://revlet.me/docs/mail-mcp/',
    'guides/zero-downtime-migration.md': 'https://revlet.me/docs/zero-downtime-migration/',
    'guides/compliance-and-legal-holds.md': 'https://revlet.me/docs/compliance-and-legal-holds/',
    'guides/troubleshooting-and-errors.md': 'https://revlet.me/docs/troubleshooting-and-errors/',
    'security/security-whitepaper.md': 'https://revlet.me/security-whitepaper/',
    'governance/privacy-policy.md': 'https://revlet.me/privacy/',
    'governance/terms-of-service.md': 'https://revlet.me/terms/',
    'governance/cookie-policy.md': 'https://revlet.me/cookies/',
    'governance/refund-policy.md': 'https://revlet.me/refund-policy/',
    'brand/branding-overview.md': 'https://revlet.me/branding/',
}

def md_inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    text = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)
    def link_sub(m):
        lbl, href = m.group(1), m.group(2)
        if href.endswith('.md'):
            href = href[:-3] + '.html'
        elif '.md#' in href:
            href = href.replace('.md#', '.html#')
        return f'<a href="{html.escape(href)}">{lbl}</a>'
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link_sub, text)
    return text

def md_to_html(md):
    lines = md.splitlines()
    out, i = [], 0
    in_code, code_buf = False, []
    in_list, list_tag = False, 'ul'
    def close_list():
        nonlocal in_list
        if in_list:
            out.append(f'</{list_tag}>')
            in_list = False
    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith('```'):
            close_list()
            if not in_code:
                lang = ln.strip()[3:].strip().lower()
                in_code = True; code_buf = []
            else:
                if lang == 'mermaid':
                    out.append('<pre class="mermaid">' + html.escape('\n'.join(code_buf)) + '</pre>')
                else:
                    out.append('<pre><code>' + html.escape('\n'.join(code_buf)) + '</code></pre>')
                in_code = False
                lang = ''
            i += 1; continue
        if in_code:
            code_buf.append(ln); i += 1; continue
        if not ln.strip():
            close_list(); i += 1; continue
        if ln.strip() == '---':
            close_list(); out.append('<hr>'); i += 1; continue
        if ln.lstrip().startswith('<'):
            close_list(); out.append(ln); i += 1; continue
        m_h = re.match(r'^(#{1,4})\s+(.+)$', ln)
        if m_h:
            close_list()
            lvl = len(m_h.group(1))
            out.append(f'<h{lvl}>{md_inline(m_h.group(2).strip())}</h{lvl}>')
            i += 1; continue
        if ln.startswith('> '):
            close_list()
            out.append(f'<blockquote><p>{md_inline(ln[2:].strip())}</p></blockquote>')
            i += 1; continue
        if '|' in ln and i + 1 < len(lines) and re.match(r'^\s*\|?[\s:-]+\|', lines[i + 1]):
            close_list()
            headers = [c.strip() for c in ln.strip().strip('|').split('|')]
            out.append('<table><thead><tr>' + ''.join(f'<th>{md_inline(h)}</th>' for h in headers) + '</tr></thead><tbody>')
            i += 2
            while i < len(lines) and '|' in lines[i] and lines[i].strip():
                cols = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                out.append('<tr>' + ''.join(f'<td>{md_inline(c)}</td>' for c in cols) + '</tr>')
                i += 1
            out.append('</tbody></table>')
            continue
        m_ul = re.match(r'^[-*]\s+(.+)$', ln)
        m_ol = re.match(r'^\d+\.\s+(.+)$', ln)
        if m_ul or m_ol:
            tag = 'ul' if m_ul else 'ol'
            body = (m_ul or m_ol).group(1)
            if not in_list or list_tag != tag:
                close_list(); out.append(f'<{tag}>'); in_list = True; list_tag = tag
            out.append(f'<li>{md_inline(body)}</li>')
            i += 1; continue
        close_list()
        out.append(f'<p>{md_inline(ln)}</p>')
        i += 1
    close_list()
    return '\n'.join(out)

CSS = '''
body{font-family:"Plus Jakarta Sans",-apple-system,BlinkMacSystemFont,sans-serif;color:#09090b;background:#fff;margin:0;line-height:1.68}
header{border-bottom:1px solid #e4e4e7;padding:16px 24px;background:#fafafa}
nav{max-width:960px;margin:0 auto;display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;font-size:14px}
nav a{color:#09090b;text-decoration:none;font-weight:600}
nav .links{display:flex;gap:16px;flex-wrap:wrap}
nav .links a{color:#52525b;font-weight:500}
main{max-width:960px;margin:0 auto;padding:40px 24px 72px}
h1{font-size:clamp(28px,4vw,40px);letter-spacing:-0.03em;line-height:1.15;margin:0 0 18px}
h2{font-size:22px;letter-spacing:-0.02em;margin:36px 0 12px;border-bottom:1px solid #f4f4f5;padding-bottom:6px}
h3{font-size:17px;margin:24px 0 8px}
a{color:#1e3a8a}
code{background:#f4f4f5;padding:2px 6px;border-radius:5px;font-size:0.9em}
pre{background:#09090b;color:#fafafa;padding:16px;border-radius:10px;overflow-x:auto}
pre code{background:none;padding:0;color:inherit}
table{width:100%;border-collapse:collapse;margin:18px 0;font-size:14px}
th,td{border:1px solid #e4e4e7;padding:9px 12px;text-align:left;vertical-align:top}
th{background:#fafafa;font-weight:600}
blockquote{border-left:3px solid #09090b;margin:16px 0;padding:4px 16px;color:#52525b;background:#fafafa}
footer{border-top:1px solid #e4e4e7;padding:24px;text-align:center;font-size:13px;color:#52525b;background:#fafafa}
'''

sitemap_urls = []
for dp, _, fns in os.walk('.'):
    if any(part.startswith('.') or part == OUT for part in dp.split(os.sep) if part != '.'):
        continue
    for fn in sorted(fns):
        if not fn.endswith('.md'): continue
        rel = os.path.normpath(os.path.join(dp, fn)).replace('\\', '/')
        if rel.startswith('./'): rel = rel[2:]
        out_rel = 'index.html' if rel == 'README.md' else rel[:-3] + '.html'
        out_path = os.path.join(OUT, out_rel)
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        raw = open(rel, encoding='utf-8').read()
        assert raw.strip(), f'Blank markdown file detected: {rel}'
        m_t = re.search(r'^#\s+(.+)$', raw, re.M)
        title = m_t.group(1).strip() if m_t else 'Revlet Documentation'
        desc = f"{title} — Official documentation and technical reference for Revlet, RevletMail, Mail MCP, and Revlet Migrator."
        self_url = BASE + ('/' if out_rel == 'index.html' else f'/{out_rel}')
        canon = CANONICAL_OVERRIDES.get(rel, self_url)
        if rel not in CANONICAL_OVERRIDES:
            sitemap_urls.append(self_url)
        ld = {
            '@context': 'https://schema.org',
            '@type': 'TechArticle',
            'headline': title,
            'description': desc,
            'url': self_url,
            'mainEntityOfPage': canon,
            'dateModified': TODAY,
            'author': {'@type': 'Person', 'name': 'Shivam Yadav'},
            'publisher': {'@type': 'Organization', 'name': 'Revlet', 'url': 'https://revlet.me', 'logo': 'https://revlet.me/brand/revlet-logo-512.png'},
        }
        body_html = md_to_html(raw)
        page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} | Revlet Docs</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{html.escape(canon)}">
<meta property="og:title" content="{html.escape(title)} | Revlet Docs">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="https://revlet.me/brand/og-revlet-1200x630.png">
<meta property="og:type" content="article">
<link rel="icon" href="https://revlet.me/favicon.ico">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap">
<script type="application/ld+json">{json.dumps(ld)}</script>
<style>{CSS}</style>
</head>
<body>
<header><nav><a href="{BASE}/">Revlet Docs</a><div class="links"><a href="https://revlet.me">revlet.me</a><a href="https://revlet.me/docs/">Guides</a><a href="https://revlet.me/trust/">Trust Center</a><a href="https://github.com/codexshivam/revlet-docs">GitHub</a></div></nav></header>
<main>{body_html}</main>
<footer>© 2026 Revlet · Founder: Shivam Yadav · <a href="mailto:hello@revlet.me">hello@revlet.me</a></footer>
{('<script type="module">import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";mermaid.initialize({startOnLoad:true,theme:"neutral"});</script>' if '<pre class="mermaid">' in body_html else '')}
</body>
</html>'''
        open(out_path, 'w', encoding='utf-8').write(page)

for static in ('robots.txt', 'llms.txt'):
    if os.path.exists(static):
        shutil.copy2(static, os.path.join(OUT, static))
if os.path.exists('assets'):
    shutil.copytree('assets', os.path.join(OUT, 'assets'), dirs_exist_ok=True)
open(os.path.join(OUT, '.nojekyll'), 'w').write('')

sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in sorted(sitemap_urls):
    sm.append(f'  <url><loc>{html.escape(u)}</loc><lastmod>{TODAY}</lastmod></url>')
sm.append('</urlset>')
open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8').write('\n'.join(sm) + '\n')
print(f'Built {len(sitemap_urls)} canonical pages + mirrored docs into {OUT}/')
