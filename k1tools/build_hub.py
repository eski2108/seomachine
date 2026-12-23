import re,html
exec(open('/tmp/claude-0/-home-claude-seomachine/1298c842-8fd7-5b3b-b5d3-4bd35f172e92/scratchpad/hub_edits.py').read())
s=open('/tmp/claude-0/-home-claude-seomachine/1298c842-8fd7-5b3b-b5d3-4bd35f172e92/scratchpad/hub5980.txt').read()
for o,n in EDITS:
    assert s.count(o)==1,o[:60]; s=s.replace(o,n)
open('/tmp/claude-0/-home-claude-seomachine/1298c842-8fd7-5b3b-b5d3-4bd35f172e92/scratchpad/hub5980_new.txt','w').write(s)
out=[]
for m in re.finditer(r'\[(et_pb_text|et_pb_blurb|et_pb_toggle)([^\]]*)\](.*?)\[/\1\]',s,re.S):
    t,a,inner=m.groups()
    if 'grw id' in inner or 'k1_quote_form' in inner or '<iframe' in inner: continue
    if re.fullmatch(r'\s*<p style="text-align: center;">[A-Za-z ]+</p>\s*',inner): continue
    if t in('et_pb_blurb','et_pb_toggle'): out.append('### '+html.unescape(re.search(r'title="([^"]*)"',a).group(1)))
    x=re.sub(r'</p>\s*','</p>\n\n',inner)
    x=re.sub(r'</ul>','</ul>\n\n',x)
    for h in (1,2,3): x=re.sub(r'<h%d[^>]*>(.*?)</h%d>'%(h,h),lambda k:'#'*h+' '+re.sub(r'<[^>]+>','',k.group(1))+'\n',x)
    x=re.sub(r'<li>(.*?)</li>',lambda k:'- '+k.group(1),x)
    x=re.sub(r'<a [^>]*href="([^"]*)"[^>]*>(.*?)</a>',lambda k:'['+re.sub(r'<[^>]+>','',k.group(2))+']('+k.group(1)+')',x)
    x=re.sub(r'</?(strong|b)>','**',x)
    x=re.sub(r'<[^>]+>','',x)
    out.append(html.unescape(x).strip())
md='\n\n'.join(out)
meta=open('/tmp/claude-0/-home-claude-seomachine/1298c842-8fd7-5b3b-b5d3-4bd35f172e92/scratchpad/hub_meta.txt').read()
open('/home/claude/seomachine/drafts/international-removals-london-2026-12-23.md','w').write(meta+md)
