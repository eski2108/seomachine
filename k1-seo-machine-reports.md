# K1 SEO Machine reports (research briefs, optimisation passes, audits)

Newest first. Every run adds its brief and scores here (plan rule 10 and the capitals block at the top of the plan). Gate G4: the ticked list goes here BEFORE the page or post is published.

---

## 14 Dec 2026 (Mon) SEO run — SEO Machine pass (G1-G5)

**G1:** all 10 files opened in full with cat at 12:43-12:45 UTC (research.md, write.md, landing-write.md, rewrite.md, optimize.md, scrub.md, agents seo-optimizer, meta-creator, internal-linker, keyword-mapper).
**G2:** briefs saved 12:47 UTC BEFORE drafting: research/brief-removals-bromley-2026-12-14.md and research/brief-best-areas-to-live-in-london-2026-12-14.md (keyword data, live UK SERPs depth 20, top 3 competitors read, gaps).
**G3/G4:** this ticked list saved to this doc BEFORE either URL was changed.
Tools: content_scrubber (scrub_file; reverted "GOV. UK" to "GOV.UK"), content_scorer, seo_quality_rater, readability_scorer (cmudict fix), keyword_analyzer (exact-phrase density used), search_intent_analyzer, landing_page_scorer (Python call).

### A. Removals Bromley — page 5008, https://www.k1removals.com/areas-covered/bromley-removals/ (refresh, text only in the existing layout)
Brief summary: "removals bromley" 390/mo KD 0; GSC 302 imp at 38.9 (biggest local query); K1 not in live UK top 20. Top 3 read: bromleyremovals.net, caseysremovals.com, coppardsremovals.co.uk; none cover Bromley Council suspension rules, neighbourhood access or worked examples.
Facts verified 14 Dec (curl of bromley.gov.uk): suspension apply at least 3 working days ahead; up to 10 bays for up to 14 days; reapply for longer, up to 4 weeks; council may visit before approving; yellow signs; dispensation (yellow lines) at least 1 working day. Bromley = largest London borough by area.
Changes: intro (BR1-BR7, Petts Wood, "removal companies in Bromley"); parking section expanded + split; NEW H2s House Removals Bromley by Home Size, Choosing a Removal Company in Bromley (5 checks), Removals Bromley in Practice (2 framed examples), Moving Out of Bromley; FAQs 5 -> 7; CTA links + UK house removals, storage-between-dates blog, moving house checklist; map changed from the Chiswick business pin to a Bromley area map (rule: area's own map, never a business pin).
Meta: title "Removals Bromley | Removal Company BR1 to BR7 | K1" (50); description "Removals Bromley for homes, flats and offices, from Beckenham to Orpington. Council parking planned for you. Book a free survey and get a written quote." (152); focus "removals bromley".
Scores: content_scorer 89.2 (humanity 100, specificity 83, structure 80, SEO 85, readability 97) / seo_quality_rater 88.2 / Flesch 68.5, grade 7.7 / exact density 0.59% (9 uses; analyzer 2.21% over-reports) / stuffing none / intent navigational-local / landing_page_scorer 53.2 (no testimonials, no ratings: K1 rule 4; hero has no button in the scored text: design rule 9).

**landing-write.md Required Elements Checklist**
- ✓ Benefit-focused H1: "Removals Bromley" (H1 kept; changing the hero = design change, rule 9)
- ✓ Clear value proposition: free survey + written quote, whole borough, in first paragraph
- ✗ Primary CTA button above the fold: hero has no button; text CTA in paragraph 2. CLASH: adding a button = layout change (rule 9, ask Dean)
- ✗ Trust signal (customer count/rating): CLASH rule 4 (no counts/ratings); reviews widget [grw] kept
- ✗ At least 2 testimonials with names: CLASH rule 4 (never invent reviews); real Google reviews widget only
- ✗ Specific results with numbers: CLASH rule 4 (no invented stats)
- ✓ Risk reversal near CTAs: "free survey", "clear written quote", "no surprises"
- ✓ Action verb in CTA ("Get a free quote", "Book a free survey")
- ✓ Benefit word in CTA ("free")
- ✓ Goal-aligned CTA copy (lead = quote request)
- ✓ First CTA within 20% of page (paragraph 2)
- ✓ CTA at end of page
- ✓ Keyword in headline; ✓ keyword in meta title; ✓ keyword in first 100 words (first sentence); ✓ 2-3+ internal links (13)
- Quality standards: ✓ 1,513 words (within K1's 900-1,400 + grid; landing-write 1,500-2,500 ✓); ✓ 3-5 CTAs (5); ✓ 7 FAQs (4-6 target; 7 keeps the 7107/7120 standard set + 2 local, N/A to cap); ✓ proper H2/H3; ✗ score ≥75 on landing scorer: 53.2, CLASH rules 4 and 9 (same as Ealing/flats/Netherlands)

**optimize.md Final Checklist (page)**
- ✓ keyword in H1 · ✓ first 100 words · ✓ 2+ H2s (7 H2s contain "Removals Bromley") · ✓ density: exact 0.59% (target 1-2% would read as stuffing on a 2-word local phrase; keyword-mapper "readability trumps density"; variants add 6 more) · ✓ 3-5+ internal links (13) · ✓ 2-3 external (2 bromley.gov.uk; a third would be filler: N/A) · ✓ title 50 (K1 ≤60) · ✓ description 152 · ✓ length vs area-page target · ✓ H1/H2/H3 hierarchy · ✓ readability grade 7.7 · ✓ images alt text (banner 8023 "Couple carrying a grey sofa down the drive of a house in Bromley") · ✓ CTA · ✓ brand voice (no man and van, no prices, no insurance, no address) · ✓ no broken links (all 200) · ✓ ready

**seo-optimizer Output Format:** Score 88/100 (keywords 21, structure 23, technical 23, UX 21). Critical issues: none after fixes (long parking paragraph split; links added). Quick wins done: keyword in "Choosing" section; links to UK removals, storage blog, checklist. Strategic: rebuild on the Brentford layout (quote form, areas grid) — needs Dean's yes (rule 9). Keyword map: H1 ✓, first 100 ✓, H2 7/9 ✓, body 0.59%, conclusion ✓, meta title ✓, meta description ✓. Featured snippet: none (local pack). Publishing: Ready.
**meta-creator Output Format:** intent local/navigational. Titles: (1 SEO) "Removals Bromley | Removal Company BR1 to BR7 | K1" 50 ✓ RECOMMENDED (keyword first + postcodes match how locals search); (2 benefit) "Removals Bromley: Free Survey, Parking Planned | K1" 51; (3 area) "Removals Bromley, Beckenham & Orpington | K1 Removals" 53; (4 question) "Moving in Bromley? Local Removals From BR1 to BR7 | K1" 54; (5 number) "Removals Bromley: 5 Checks Before You Book | K1" 47. Descriptions: (1) chosen above, 152, benefit+CTA; (2) "Removal company in Bromley for houses, flats and offices. We arrange the council parking suspension. Free survey and a clear written quote." 143; (3) "Moving in or out of Bromley? We plan parking, access and both ends of your move, from Beckenham to Orpington. Book a free survey today." 141. Competitor titles lead on "local"/"inexpensive"; ours leads on postcodes + parking.
**internal-linker Output Format:** links in page: contact (x3), 33-council table, house moves, flats, office, packing, storage, international hub, areas covered, UK house removals, storage-between-dates blog, moving house checklist London. Balance: 1 pillar (areas), 4 blog, 7 service. Cross-links IN: new blog 2377 links to Bromley page (families section); 33-council table already names Bromley (no edit needed). Not pursued: Brentford/sibling area pages (other side of London, irrelevant).
**keyword-mapper Output Format:** primary "removals bromley" exact 9 / 1,513 = 0.59%; secondary: removal companies bromley (intro + choosing H2 variant), removal company bromley (H2 "Choosing a Removal Company in Bromley"), house removals bromley (H2), bromley removals (URL). Placement: H1 ✓ first 100 ✓ H2s 7 ✓ last section ✓ title ✓ description ✓ slug ✓ (bromley-removals) alt ✓ (Bromley). LSI: Beckenham, Orpington, BR1, parking suspension, Bromley Council, survey. Cannibalisation: none (only Bromley page). Integration score 88.

### B. Best Areas to Live in London — post 2377, https://www.k1removals.com/blog/nice-places-to-live-in-london-by-region/ (major rewrite, URL kept)
Brief summary: "best areas to live in london" 2,900/mo KD 0; nice places/best places to live in london 2,900 each; ~110 GSC queries, ~800 impressions at 10-45, 0 clicks; K1 not in live UK top 20. Top 3 read: rightnowresidential.co.uk, housinganywhere.com, writerrelocations.com. Gaps: the move itself by borough, how to check an area yourself, West London depth.
Facts: Richmond upon Thames lowest crime rate of London boroughs in 2024 (60.7 offences per 1,000), Kingston 2nd (Met Police data, Nub News, fetched 14 Dec); notice periods from K1's 33-council table (Ealing/Bromley 3 working days, Southwark 7 days, Hounslow 10 working days, Richmond allow 10, Camden 17 days). Old unsourced house-price and crime figures removed.
Meta: title "Best Areas to Live in London: Guide by Lifestyle | K1" (53); description "The best areas to live in London: Richmond, Chiswick and Dulwich for families, Islington and Hackney for young professionals, plus how to check safety." (151); focus "best areas to live in london". FAQPage schema (6).
Scores: content_scorer 92.2 (humanity 90, specificity 82, structure 100, SEO 100, readability 97) / seo_quality_rater 94.2 / Flesch 66.5, grade 7.8 / exact density 0.49% (10), keyword cluster 0.78% / stuffing none / intent commercial-investigation (informational guide).

**write.md SEO Checklist**
- ✓ keyword in H1 · ✓ first 100 words (first sentence) · ✓ 2+ H2s (At a Glance, Families, Young Professionals) · ✓ density: exact 0.49%, cluster 0.78%; 1-2% of a 6-word phrase would mean 20-40 repeats (keyword-mapper: readability trumps density) · ✓ 3-5+ internal links (13) · ✓ 2-3 external (police.uk, GOV.UK school tables, TfL, Nub News) · ✓ title 53 · ✓ description 151 · ✓ 2,045 words · ✓ H2/H3 hierarchy · ✓ readability (Flesch 66.5)
**write.md AI Search Optimization Checklist**
- ✓ direct answer in first sentence · ✓ Key Takeaways block (5 specific bullets) after intro · ✓ meta description answers the query · ✗→N/A YouTube embed: no official-source video found that could be verified (same as 7, 9, 11 Dec); not embedding an unverified third-party video · ✓ FAQ in natural-language questions (PAA-based) · ✓ one idea per section · ✓ author "K1 Removals"
**write.md Engagement Checklist**
- ✓ hook (question: "So where do you start when London has 32 boroughs...") · ✓ APP (agree: you know the names; promise: short list + checks + moving; preview) · ✓ 3 mini-stories, each labelled "Example (not a real customer)" (Hartley family, Daniel, Sarah) · ✓ 3 contextual CTAs (after takeaways, after How to Choose, conclusion) · ✓ first CTA within 500 words (~330) · ✓ paragraphs ≤4 sentences (scorer flags 1 by splitting on "60.7"/"police.uk"; real count 3) · ✓ sentence rhythm varied
**optimize.md Final Checklist** — ✓ all lines as above; ✓ featured image alt text (8275 "Couple carrying a yellow armchair across Primrose Hill with the London skyline behind"); ✓ CTA; ✓ brand voice; ✓ no broken links (internal 200; police.uk/TfL 403 to scripts only, live in browsers); ✓ ready. Image note: featured 8275 shows the Shard twice in the skyline (AI artefact) — existing photo, FLAGGED to Dean, not swapped (Dean's 7 Nov rule B).
**seo-optimizer Output Format:** Score 92/100 (keywords 22, structure 24, technical 23, UX 23). Critical: none. Quick wins applied: contractions, keyword in Families/How to Choose/FAQ, split 4 long paragraphs. Strategic: refresh yearly; consider dedicated "safest areas" section expansion. Keyword map H1 ✓, first 100 ✓, H2s 3 ✓, conclusion ✓, title ✓, description ✓. Featured snippet: table "at a glance" + direct answer. FAQ schema: yes. Publishing: Ready.
**meta-creator Output Format:** Titles: (1) "Best Areas to Live in London: Guide by Lifestyle | K1" 53 RECOMMENDED (matches 2,900/mo term + intent); (2) "Best Areas to Live in London for Families & Pros | K1" 53; (3) "Where to Live in London? Best Areas by Lifestyle | K1" 52; (4) "Nice Places to Live in London: Best Areas Compared" 50; (5) "Best and Safest Areas to Live in London (2026 Guide)" 52. Descriptions: (1) chosen, 151, answer-first; (2) "Looking for nice places to live in London? Compare the best areas for families, young professionals and safety, and how to plan the move." 140; (3) "Richmond had London's lowest crime rate in 2024. See the best areas to live in London by lifestyle, how to check a street, and moving tips." 141.
**internal-linker Output Format:** Chiswick, Ealing, Bromley, White City, West London area pages; new-build flat blog; relocating to London guide; 33-council table; moving house checklist London; house removals hub; contact x3. Pillar 1 (house removals), area pages 5, blogs 4. Cross-links IN: Bromley page (none needed); relocating-to-London guide 6996 already links? check later (not changed today).
**keyword-mapper Output Format:** primary exact 10/2,045 = 0.49%; secondaries: nice places to live in london (H2 + 3), best places to live in london (2), safest places to live in london (H2 + 1), where to live in london (H2 How to Choose... + FAQ). LSI: boroughs, commute, zones, schools, crime map, Elizabeth line. Cannibalisation: relocating-to-London guide 6996 targets relocation steps (different intent). Integration score 90.

**G5:** SEO Machine pass DONE for both (G1-G4 complete before publishing). Open items noted: landing scorer below 75 (rule 4/9 clashes), YouTube N/A, blog image flag for Dean.

---

# Older sections (condensed; newest first)

## 11 Dec 2026: Flat Removals London (page 5930, refreshed in place) + blog "Moving Abroad from the UK: The Complete Checklist" (post 7969, rewrite)
- G1-G5 all done: playbooks opened in full ~06:48-06:50 UTC; briefs saved 06:56 UTC before drafting; ticked lists saved ~07:01 UTC before either URL changed (07:02 UTC). Full section condensed 14 Dec.
- Keywords: flat removals london 70 KD 0; moving abroad from uk 720 KD 7 (new primary for 7969). Competitors read: OIS, Alexanders, Happy2Move; HSBC, Wise, Shipit.
- Scores: page content 89.5 / rater 89.0 / Flesch 73.5 / exact density 0.84% / landing 56.0 (rule 4 clash); blog 93.7 / 94.2 / 68.8 / 1.56%. Facts: HMRC P85/SA109 by post (31 Oct paper deadline), gov.uk moving-or-retiring-abroad, pets AHC 10 days / 6 months, NHS residence rule + S1.
- Repair: flats process tab 1 opening shortcode restored. Featured 8270 kept, checked at 100%, alt updated. FAQPage (6). IndexNow 200.
- ✗ items: testimonials/results (rule 4), page density under 1%, page ~1,790 words, readability grade under 8, YouTube N/A.

## 9 Dec 2026: Removals to the Netherlands (page 8469, new) + blog "Moving to the USA from the UK" (post 7761, rewrite)
- G1-G5 all done: playbooks opened in full ~06:49 UTC; briefs saved before drafting; ticked lists saved before 8469 was published (built as a draft) and before 7761 changed (~07:04 UTC).
- Scores: page content 93.2 / rater 89.0 / Flesch 68.0 / exact density 0.62% / landing 54.8 (rule 4 clash); blog 94.8 / 90.5 / 73.4 / 0.45% (cluster of 6 variants). Banner 8470 (Amsterdam canal, attempt 2 checked at 100%). Facts: Douane removal-goods relief, BSN/gemeente, IND permit, GOV.UK AHC; 19 CFR 148.52, CBP Form 3299, CDC dog rule. Links IN from 1035, 5980, 8458. IndexNow 200 (5 URLs).
- ✗ items: named testimonials and numbered results (rule 4), readability grade under 8, YouTube N/A (no verified official video).

## 7 Dec 2026: Removals Ealing (page 6179, improved in place) + blog "Moving from London to Manchester" (post 7788, rewrite)
- G1-G5 all done (playbooks ~13:09 UTC; briefs before drafting; ticked lists ~13:18 UTC; URLs changed 13:19 UTC).
- Scores: page content 84.8 / rater 93.0 / Flesch 67.3 / exact density 0.55% / landing 54.8; blog 93.6 / 94.2 / 70.5 / 1.77%. Facts: Ealing Council suspensions (3/7 working days, 5 m bays, 2 working days to change), Brentham Garden Suburb, Manchester City Council 5 working days, Clean Air GM (no charging CAZ, Jan 2025). Featured 8223 kept, checked at 100%.
- ✗ items: testimonials/results (rule 4), page exact density under 1%, blog ~1,980 words, readability grade under 8, YouTube N/A.

## 4 Dec 2026: House Removals London (page 4461) + blog "Moving House Tips" (post 7092)
- G1-G5 all done: playbooks opened in full at the start; briefs saved 06:57 UTC before drafting; ticked lists saved ~07:02 UTC before either URL changed (07:03 UTC). Full section condensed 7 Dec.
- Keywords: house removals london 880 KD 16; house movers london 880 KD 16; moving house tips 720 KD 4. Competitors read: Fantastic Services home removals + central London, reallymoving London / MoneySavingExpert, The Guardian, Selectra.
- Final scores: page content 87.0 / rater 90.5 / Flesch 68.6 / exact density 0.99% / landing_page_scorer 61.0 (rule 4 clash); blog 89.7 / 96.8 / 76.7 / 1.08%. After Dean's "Do it all" the page was rebuilt on the Brentford 7120 layout (~11:33 UTC): content 88.0 / rater 89.5 / Flesch 67.1.
- ✗ items: named testimonials and numbered results (rule 4), readability grade under 8, page exact density just under 1%; YouTube N/A (no verified official video).
- Facts checked 4 Dec: Congestion Charge hours (Visit London/TfL, Mar 2026), ULEZ all boroughs, Royal Mail redirection 5 working days / up to 3 months ahead, Citizens Advice, HSE, GOV.UK licence address.
- Blog banner 8464 (Chalcot Square, Primrose Hill), checked at 100%. Contact page fixed the same day by the "K1 Copy Fixes" plugin (insurance and "Based in Chiswick" lines replaced).

## 2 Dec 2026: European Removals (page 1035) + blog "Moving to the Netherlands from the UK" (post 8458)
- G1-G5 all done (briefs 06:54 UTC; ticked lists ~07:01; published ~07:05).
- Scores: page content 93.2 / rater 89.0 / Flesch 65.2 / landing 54.8; blog 97.0 / 90.5 / 67.4 / density 0.57%. Facts: Reg 1186/2009, douane.nl, ind.nl, BRP 5 days, GOV.UK pets (no GB-held EU pet passports into the EU from 22 Apr 2026), EES fully live 10 Apr 2026. ETIAS not mentioned. Banners 8456/8457.

## 30 Nov 2026: Removals Brentford (page 7120) + blog "Moving House with a Cat" (post 8449)
- Scores: page 88.5 / 88.5 / Flesch 66.4 / landing 60.2; blog 98.8 / 94.2 / 78.3. Full G1-G4 gate done.

## 27 Nov 2026: Shredding Services London (page 8440) + blog "How Long to Keep Business Records" (post 8442)
- Scores: page 87.2 / 88.0 / 63.1; blog 91.8 / 90.2 / 69.8. For Dean: how shredding is done (on-site or collected, which company, BS EN 15713, certificate).

## 25 Nov 2026: Removals to Portugal (page 1045) + blog "Moving to Portugal from the UK" (post 8434)
- Scores: page 86.0 / 91.8 / 63.5; blog 87.9 / 87.8 / 61.7. Banners 8431, 8432.

## 20 Nov 2026: Removals West London (page 8416) + blog "Removal Van Sizes" (post 5851)
- Scores: page 94.5 / 85.5 / 65.3; blog 92.1 / 86.5 / 73.3. Banners 8427/8428.

## 18 Nov 2026: USA page 8099 + blog 8101; 24 catch-up rewrites; site-wide audit
- USA page 92.5 / 90.2 / 68.8; blog 92.8 / 93.2 / 63.1. All 24 catch-up URLs reached content 83.8+, rater 80.8+, Flesch 59.7-72.3. Site-wide audit: 84 live pages/posts at content 70+, rater 80+, Flesch 55+. 30 Nov re-run: median content 90.9, none below 70; homepage Flesch 49.2 (not touched, Dean's rule).
