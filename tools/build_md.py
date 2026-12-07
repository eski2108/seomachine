import sys, re
from bs4 import BeautifulSoup
from markdownify import markdownify as md
SP='/tmp/claude-0/-home-claude-seomachine/865f9cf1-93f2-5801-bddf-afaacf85b038/scratchpad'
# Ealing: whole page as it will be
s=BeautifulSoup(open(SP+'/removals-ealing.html').read(),'html.parser')
main=s.find(id='main-content')
for t in main.find_all(['script','style','form','iframe']):t.decompose()
txt=str(main)
intro=open('drafts/ealing-intro.html').read(); streets=open('drafts/ealing-streets.html').read()
h=BeautifulSoup(txt,'html.parser')
# collect pieces
def section_text(start_h2, end_h2):
    out=[];on=False
    for el in h.find_all(['h2','h3','p','li']):
        t=el.get_text(' ',strip=True)
        if el.name=='h2' and start_h2 in t: on=True
        elif el.name=='h2' and end_h2 and end_h2 in t: on=False
        if on and t: out.append(('#'*int(el.name[1])+' ' if el.name[0]=='h' else ('- ' if el.name=='li' else ''))+t)
    return '\n\n'.join(out)
services=section_text('What You Get','How Removals')
process=section_text('How Removals','Removals in Ealing: Streets')
faq_titles=[x.get_text(strip=True) for x in h.select('.et_pb_toggle_title')]
faq_bodies=[x.get_text(' ',strip=True) for x in h.select('.et_pb_toggle_content')]
faqs='\n\n'.join(f'### {a}\n\n{b}' for a,b in zip(faq_titles,faq_bodies))
newfaq=open('drafts/ealing-newfaqs.md').read()
guides=section_text('Helpful Guides','Other Areas')
out=f"""---
Meta Title: {sys.argv[1]}
Meta Description: {sys.argv[2]}
Primary Keyword: removals ealing
---

# Removals Ealing, W5 & W13

{md(intro,heading_style='ATX')}

{services}

{process}

{md(streets,heading_style='ATX')}

## Removals Ealing FAQs

{faqs}

{newfaq}

{guides}
"""
out=re.sub(r'\n{3,}','\n\n',out).replace('\xa0',' ')
open('drafts/removals-ealing-2026-12-07.md','w').write(out)
# Manchester
b=open('drafts/moving-from-london-to-manchester-2026-12-07.html').read()
m=f"""---
Meta Title: {sys.argv[3]}
Meta Description: {sys.argv[4]}
Primary Keyword: moving from london to manchester
---

# Moving from London to Manchester: A Practical Guide

{md(b,heading_style='ATX')}
"""
m=re.sub(r'\n{3,}','\n\n',m)
open('drafts/moving-from-london-to-manchester-2026-12-07.md','w').write(m)
print('ok')
