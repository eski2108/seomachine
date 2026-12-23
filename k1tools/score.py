import sys,re,json
sys.path.insert(0,'/home/claude/seomachine/data_sources/modules')
from content_scorer import ContentScorer
from seo_quality_rater import SEOQualityRater
from readability_scorer import ReadabilityScorer
from keyword_analyzer import KeywordAnalyzer
from search_intent_analyzer import SearchIntentAnalyzer
from landing_page_scorer import score_landing_page
path,kw=sys.argv[1],sys.argv[2]; sec=sys.argv[3].split('|') if len(sys.argv)>3 else []
landing = len(sys.argv)>4 and sys.argv[4]=='landing'
raw=open(path).read()
fm=re.match(r'---\n(.*?)\n---\n',raw,re.S); meta={}
if fm:
    for l in fm.group(1).splitlines():
        if ':' in l: k,v=l.split(':',1); meta[k.strip()]=v.strip()
body=raw[fm.end():] if fm else raw
mt,md=meta.get('Meta Title',''),meta.get('Meta Description','')
words=len(re.findall(r"[A-Za-z0-9’']+",re.sub(r'\(http[^)]*\)','',body)))
plain=re.sub(r'\(http[^)]*\)','',body).lower()
exact=len(re.findall(r'\b'+re.escape(kw.lower())+r'\b',plain))
links=re.findall(r'\]\((http[^)]*)\)',body)
il=[l for l in links if 'k1removals.com' in l]; el=[l for l in links if 'k1removals.com' not in l]
cs=ContentScorer().score(raw,{'meta_title':mt,'meta_description':md,'primary_keyword':kw,'secondary_keywords':sec})
sq=SEOQualityRater().rate(body,mt,md,kw,sec,exact/words*100,len(il),len(el))
rd=ReadabilityScorer().analyze(body)
ka=KeywordAnalyzer().analyze(body,kw,sec)
si=SearchIntentAnalyzer().analyze(kw)
print('words',words,'| exact',exact,'density %.2f%%'%(exact/words*100),'| internal',len(il),'external',len(el))
print('title',len(mt),'desc',len(md))
print('CONTENT',cs.get('composite_score'), {k:round(v.get('score',0),1) for k,v in cs.get('dimensions',{}).items()})
print('content fixes',cs.get('priority_fixes',[])[:5])
print('RATER',sq.get('overall_score'), sq.get('grade'), {k:v for k,v in sq.get('category_scores',{}).items()})
print('rater issues',[i for i in sq.get('critical_issues',[])][:5], sq.get('warnings',[])[:6])
rm=rd.get('readability_metrics',{})
print('FLESCH',rm.get('flesch_reading_ease'),'grade',rm.get('flesch_kincaid_grade'),'| readability score',rd.get('overall_score'),rd.get('grade'))
print('readability recs',rd.get('recommendations',[])[:4])
pk=ka.get('primary_keyword',{})
print('KW analyzer density',pk.get('density'),'stuffing',ka.get('keyword_stuffing',{}).get('risk_level'))
print('INTENT',si.get('primary_intent'),si.get('confidence'))
if landing:
    lp=score_landing_page(body,'seo','lead',mt,md,kw)
    print('LANDING',lp.get('overall_score'),lp.get('grade'),'critical',lp.get('critical_issues',[])[:6])
