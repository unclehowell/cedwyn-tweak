#!/usr/bin/env python3
"""Regenerate public/dashboard.json: 71-slot registry + per-repo CHANGELOG.md
(commits via GitHub API where a repo has no dated changelog entries).
Run manually; the page itself makes one runtime request (dashboard.json)."""
import json, re, urllib.request, concurrent.futures, datetime, os
MONTHS={m:i+1 for i,m in enumerate(['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec'])}
def get(url):
    last=None
    for attempt in range(3):
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'tweak-dashboard'})
            with urllib.request.urlopen(req,timeout=20) as r: return r.read().decode('utf-8','replace')
        except Exception as e:
            last=e
            partial=getattr(e,'partial',None)
            if partial:
                try: return partial.decode('utf-8','replace')
                except Exception: pass
    raise last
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
    try:
        apps=json.loads(get('https://bucklerfamily.estate/webapps/index.json'))['apps']
    except Exception:
        # Registry unreachable (e.g. site quota): fall back to the last
        # gathered dashboard beside this script as the registry, and
        # still refresh every changelog. Counts must not silently drop.
        prev=json.load(open(os.path.join(os.path.dirname(__file__),'..','public','dashboard.json')))
        apps=[{'slot':a['slot'],'id':a['id'],'title':a['title'],'path':a['path'],'group':a.get('group','')} for a in prev['apps']]
        print('registry fallback: previous dashboard,',len(apps),'apps')
    split=json.loads(get('https://raw.githubusercontent.com/unclehowell/bucklerfamily-estate/main/split-repos.json'))['apps']
    bypath={a['page']:a['repo'] for a in split}
    try:
        prev=json.load(open(os.path.join(os.path.dirname(__file__),'..','public','dashboard.json')))
        prev_by_slot={a['slot']:a.get('entries',[]) for a in prev['apps']}
        prev_repo={a['id']:a.get('repo') for a in prev['apps'] if a.get('repo')}
    except Exception:
        prev_by_slot={}; prev_repo={}
    extra={'/fb2/':'unclehowell/cedwyn-fb','/emails/':'unclehowell/cedwyn-emails','/preservation-reply/':'unclehowell/cedwyn-preservation'}
    def work(a):
        # Registry slugs can move; resolve the repo by path, by any
        # registry route, or by the repo kept against the same id.
        repo=bypath.get(a['path']) or extra.get(a['path'])
        if not repo:
            for route in a.get('routes') or []:
                repo=bypath.get(route) or extra.get(route)
                if repo: break
        if not repo: repo=prev_repo.get(a['id'])
        entries=[]
        if repo:
            try: entries=parse(get(f'https://raw.githubusercontent.com/{repo}/main/CHANGELOG.md'))
            except Exception: pass
            if not entries:
                try:
                    rows=json.loads(get(f'https://api.github.com/repos/{repo}/commits?per_page=30'))
                    entries=[{'date':c['commit']['author']['date'][:10],'title':c['commit']['message'].split('\n')[0][:200],'body':'','source':'commit','url':c['html_url']} for c in rows if not c['commit']['message'].lower().startswith(('merge ','build reports'))]
                except Exception: pass
        # Union with the previous gathered copy: commit windows roll and
        # changelogs get edited, but this slice must never lose history
        # (the union of webapp slices must rebuild the centre).
        prev_entries=prev_by_slot.get(a['slot'],[])
        seen={(e['date'],e['title']) for e in entries}
        entries=entries+[e for e in prev_entries if (e['date'],e['title']) not in seen]
        entries.sort(key=lambda e:e['date'])
        return {'slot':a['slot'],'id':a['id'],'title':a['title'],'path':a['path'],'group':a.get('group',''),'repo':repo,'entries':entries}
    with concurrent.futures.ThreadPoolExecutor(12) as ex: result=list(ex.map(work,apps))
    out={'generated_at':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),'total':len(result),
         'source':'Live /webapps/index.json registry (71 slots); per-repo CHANGELOG.md, commits where no changelog','apps':result}
    path=os.path.join(os.path.dirname(__file__),'..','public','dashboard.json')
    json.dump(out,open(path,'w'),indent=1)
    print(len(result),'apps',sum(len(a['entries']) for a in result),'entries')
if __name__=='__main__': main()
