#!/usr/bin/env python3
"""Regenerate public/dashboard.json: 71-slot registry + per-repo CHANGELOG.md
(commits via GitHub API where a repo has no dated changelog entries).
Run manually; the page itself makes one runtime request (dashboard.json)."""
import json, re, urllib.request, concurrent.futures, datetime, os
MONTHS={m:i+1 for i,m in enumerate(['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec'])}
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':'tweak-dashboard'})
    with urllib.request.urlopen(req,timeout=20) as r: return r.read().decode('utf-8','replace')
def find_date(s):
    m=re.search(r'(20\d\d)-(\d\d)-(\d\d)',s)
    if m: return m.group(0)
    m=re.search(r'(\d{1,2})\s+(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+(20\d\d)',s,re.I)
    if m: return f"{m.group(3)}-{MONTHS[m.group(2).lower()]:02d}-{int(m.group(1)):02d}"
    return None
def parse(text):
    entries=[];cur=None
    for line in text.splitlines():
        if line.startswith('## '):
            if cur: entries.append(cur)
            cur={'title':line[3:].strip(),'date':find_date(line),'body':[]}
        elif cur is not None and line.strip(): cur['body'].append(line.rstrip())
    if cur: entries.append(cur)
    out=[]
    for e in entries:
        body='\n'.join(e['body']).strip()
        if e['date'] and (body or len(re.sub(r'[\[\]0-9.\-— ]','',e['title']))>8):
            out.append({'date':e['date'],'title':e['title'][:200],'body':body[:1500],'source':'changelog'})
    return out
def main():
    apps=json.loads(get('https://bucklerfamily.estate/webapps/index.json'))['apps']
    split=json.loads(get('https://raw.githubusercontent.com/unclehowell/bucklerfamily-estate/main/split-repos.json'))['apps']
    bypath={a['page']:a['repo'] for a in split}
    extra={'/fb2/':'unclehowell/cedwyn-fb','/emails/':'unclehowell/cedwyn-emails','/preservation-reply/':'unclehowell/cedwyn-preservation'}
    def work(a):
        repo=bypath.get(a['path']) or extra.get(a['path']); entries=[]
        if repo:
            try: entries=parse(get(f'https://raw.githubusercontent.com/{repo}/main/CHANGELOG.md'))
            except Exception: pass
            if not entries:
                try:
                    rows=json.loads(get(f'https://api.github.com/repos/{repo}/commits?per_page=30'))
                    entries=[{'date':c['commit']['author']['date'][:10],'title':c['commit']['message'].split('\n')[0][:200],'body':'','source':'commit','url':c['html_url']} for c in rows if not c['commit']['message'].lower().startswith(('merge ','build reports'))]
                except Exception: pass
        entries.sort(key=lambda e:e['date'])
        return {'slot':a['slot'],'id':a['id'],'title':a['title'],'path':a['path'],'group':a.get('group',''),'repo':repo,'entries':entries}
    with concurrent.futures.ThreadPoolExecutor(12) as ex: result=list(ex.map(work,apps))
    out={'generated_at':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'total':len(result),
         'source':'Live /webapps/index.json registry (71 slots); per-repo CHANGELOG.md, commits where no changelog','apps':result}
    path=os.path.join(os.path.dirname(__file__),'..','public','dashboard.json')
    json.dump(out,open(path,'w'),indent=1)
    print(len(result),'apps',sum(len(a['entries']) for a in result),'entries')
if __name__=='__main__': main()
