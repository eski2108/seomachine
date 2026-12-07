import sys, json, re, os
sys.path.insert(0, '/home/claude/seomachine/data_sources/modules')
from content_scorer import ContentScorer
from seo_quality_rater import rate_seo_quality
from readability_scorer import score_readability
from keyword_analyzer import analyze_keywords
from search_intent_analyzer import analyze_intent
md_path, meta_path = sys.argv[1], sys.argv[2]
md = open(md_path).read(); meta = json.load(open(meta_path))
kw = meta['primary_keyword']
body = re.sub(r'^---.*?---\n', '', md, flags=re.S)
text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', body)
plain = re.sub(r'[#>*_|`-]', ' ', text)
words = re.findall(r"[A-Za-z0-9'’]+", plain)
n = len(words)
exact = len(re.findall(r'\b' + re.escape(kw) + r'\b', plain.lower()))
links = re.findall(r'\]\((http[^)]+)\)', body)
internal = [l for l in links if 'k1removals.com' in l]; external = [l for l in links if 'k1removals.com' not in l]
cs = ContentScorer().score(md, {'meta_title': meta['title'], 'meta_description': meta['description'], 'primary_keyword': kw, 'secondary_keywords': meta.get('secondary', [])})
sq = rate_seo_quality(body, meta['title'], meta['description'], kw, meta.get('secondary', []), round(exact*len(kw.split())/n*100, 2), len(set(internal)), len(set(external)))
rd = score_readability(body)
ka = analyze_keywords(body, kw, meta.get('secondary', []))
si = analyze_intent(kw)
# paragraphs over 4 sentences
over = []
for p in body.split('\n\n'):
    p = p.strip()
    if not p or p.startswith(('#', '-', '|', '1.', '2.', '3.', '4.', '5.')): continue
    s = [x for x in re.split(r'(?<=[.!?])\s+', re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', p)) if len(x.split()) > 2]
    if len(s) > 4: over.append((len(s), p[:80]))
print(json.dumps({
 'words': n, 'exact_uses': exact, 'exact_density_pct': round(exact*len(kw.split())/n*100, 2),
 'internal_unique': len(set(internal)), 'external_unique': len(set(external)),
 'content_scorer': cs.get('composite_score'), 'passed': cs.get('passed'),
 'dims': {k: v.get('score') for k, v in cs.get('dimensions', {}).items()},
 'priority_fixes': cs.get('priority_fixes', [])[:6],
 'seo_rater': sq.get('overall_score'), 'seo_cats': sq.get('category_scores'), 'seo_critical': sq.get('critical_issues', [])[:5], 'seo_warnings': sq.get('warnings', [])[:6],
 'flesch': rd.get('readability_metrics', {}).get('flesch_reading_ease'), 'grade': rd.get('readability_metrics', {}).get('flesch_kincaid_grade'), 'read_score': rd.get('overall_score'), 'read_grade': rd.get('grade'),
 'kw_analyzer_density': ka.get('primary_keyword', {}).get('density'), 'stuffing': ka.get('keyword_stuffing', {}).get('risk_level'),
 'intent': si.get('primary_intent'), 'intent_conf': si.get('confidence'),
 'paras_over_4': over, 'title_len': len(meta['title']), 'desc_len': len(meta['description'])
}, indent=1, default=str))
