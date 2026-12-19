#!/usr/bin/env python3
"""Build the human-readable updates view and its RSS feed from updates/updates.json.
  python3 tools/build_updates.py                 writes WHATS-NEW.md, updates/index.html, updates/feed.xml
  python3 tools/build_updates.py --site DIR URL   also writes DIR/index.html and DIR/feed.xml for a website at URL
Entries: {"date","kind":"update|learning","title","summary","applies_to","links":[{"label","url"}]}. Newest first on output."""
import html, json, sys, datetime, email.utils
from pathlib import Path
R=Path(__file__).resolve().parent.parent; D=json.loads((R/'updates/updates.json').read_text())
E=sorted(D['entries'], key=lambda e:e['date'], reverse=True); e_=html.escape
FOLLOW=D['follow_prompt']
def rss(base):
    items=[]
    for i,x in enumerate(E):
        dt=datetime.datetime.fromisoformat(x['date']+'T09:00:00+00:00'); link=(x.get('links') or [{}])[0].get('url') or base
        body=e_(x['summary'])+(' Applies to: '+e_(x['applies_to']) if x.get('applies_to') else '')
        items.append('<item><title>%s</title><link>%s</link><guid isPermaLink="false">%s#%s-%d</guid><pubDate>%s</pubDate><category>%s</category><description>%s</description></item>'%(e_(x['title']),e_(link),e_(D['repo_url']),x['date'],len(E)-i,email.utils.format_datetime(dt),x['kind'],e_(body)))
    return '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>%s</title><link>%s</link><atom:link href="%sfeed.xml" rel="self" type="application/rss+xml"/><description>%s</description><language>en</language>\n%s\n</channel></rss>\n'%(e_(D['title']),e_(base),e_(base),e_(D['description']),'\n'.join(items))
def page(base):
    rows=[]; month=None
    for x in E:
        m=datetime.date.fromisoformat(x['date']).strftime('%B %Y')
        if m!=month: rows.append('<h2>%s</h2>'%m); month=m
        links=' '.join('<a href="%s">%s</a>'%(e_(l['url']),e_(l['label'])) for l in x.get('links') or [])
        rows.append('<article class="%s"><div class="meta"><time>%s</time><span class="kind">%s</span></div><h3>%s</h3><p>%s</p>%s%s</article>'%(x['kind'],x['date'],'Learning' if x['kind']=='learning' else 'Update',e_(x['title']),e_(x['summary']),('<p class="applies"><strong>Applies to:</strong> %s</p>'%e_(x['applies_to'])) if x.get('applies_to') else '',('<p class="links">%s</p>'%links) if links else ''))
    return '''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>%s</title><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="color-scheme" content="light">
<link rel="alternate" type="application/rss+xml" title="%s" href="feed.xml">
<style>body{font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,sans-serif;color:#1f2933;background:#fafbfc;margin:0}main{max-width:760px;margin:0 auto;padding:32px 20px 64px}h1{font-size:30px;margin:0 0 6px}h2{font-size:15px;text-transform:uppercase;letter-spacing:.06em;color:#5b6470;margin:34px 0 8px}h3{font-size:18px;margin:4px 0 4px}.sub{color:#5b6470;margin:0 0 18px}article{background:#fff;border:1px solid #e3e6ea;border-radius:10px;padding:14px 16px;margin:10px 0}article.learning{border-left:4px solid #2f7d5b}.meta{font-size:13px;color:#5b6470;display:flex;gap:10px}.kind{font-weight:600}.applies,.links{font-size:14px;margin:6px 0 0}a{color:#1d4ed8}.follow{background:#fff;border:1px solid #e3e6ea;border-radius:10px;padding:14px 16px;margin:18px 0}pre{white-space:pre-wrap;background:#f3f5f7;border-radius:8px;padding:10px 12px;font-size:14px}</style></head>
<body><main>
<h1>%s</h1><p class="sub">%s</p>
<div class="follow"><strong>Follow it.</strong> <a href="feed.xml">RSS feed</a> · <a href="%s">Repository</a> · <a href="%s/commits/main">Commits</a>
<p><strong>Have your agent follow this.</strong> Give an agent a daily timer and this instruction:</p><pre>%s</pre></div>
%s
</main></body></html>
'''%(e_(D['title']),e_(D['title']),e_(D['title']),e_(D['description']),e_(D['repo_url']),e_(D['repo_url']),e_(FOLLOW),'\n'.join(rows))
md=['# What\'s new\n',D['description'],'','Human-readable page and RSS: `updates/index.html`, `updates/feed.xml`. Source of this file: `updates/updates.json` (run `python3 tools/build_updates.py`).','','**Have your agent follow this.** Give an agent a daily timer and this instruction:','','> '+FOLLOW,'']
month=None
for x in E:
    m=datetime.date.fromisoformat(x['date']).strftime('%B %Y')
    if m!=month: md.append('## '+m+'\n'); month=m
    md.append('- **%s · %s: %s** %s%s%s'%(x['date'],'Learning' if x['kind']=='learning' else 'Update',x['title'],x['summary'],(' *Applies to: %s.*'%x['applies_to'].rstrip('.')) if x.get('applies_to') else '',''.join(' [%s](%s)'%(l['label'],l['url']) for l in x.get('links') or [])))
(R/'WHATS-NEW.md').write_text('\n'.join(md)+'\n'); (R/'updates/index.html').write_text(page(D['pages_url'])); (R/'updates/feed.xml').write_text(rss(D['pages_url']))
if '--site' in sys.argv:
    i=sys.argv.index('--site'); d=Path(sys.argv[i+1]); url=sys.argv[i+2]; d.mkdir(parents=True,exist_ok=True); (d/'index.html').write_text(page(url)); (d/'feed.xml').write_text(rss(url))
print('built', len(E), 'entries')
