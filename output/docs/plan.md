# !!! READ THIS FIRST — DEAN'S RULE, 18 NOV 2026 !!!
**EVERY RUN MUST DO THE FULL SEO MACHINE PASS ON EVERY NEW OR REBUILT PAGE AND BLOG. NO SHORTCUTS. NO "CLOSE ENOUGH".**
**RESEARCH.MD (KEYWORDS + LIVE SERP + TOP 3 COMPETITORS + WRITTEN BRIEF) → WRITE.MD → CONTENT_SCORER (70+) → SEO_QUALITY_RATER (80+) → READABILITY_SCORER → KEYWORD_ANALYZER → SEARCH_INTENT_ANALYZER → CONTENT_SCRUBBER → SEO-OPTIMIZER, META-CREATOR, INTERNAL-LINKER AND KEYWORD-MAPPER CHECKLISTS → OPTIMIZE.MD → SCRUB.MD → FIX AND RE-SCORE.**
**CHECK EVERY IMAGE AT 100% (FACES AND HANDS). SCREENSHOT AT 1366PX AND 390PX NEXT TO BRENTFORD 7120 AFTER THE LAST EDIT.**
**SAVE THE BRIEF AND SCORES IN `claude/k1-seo-machine-reports.md`. FULL DETAIL IN HARD RULE 10 BELOW.**
**IF ANY STEP IS SKIPPED OR BLOCKED, SAY "NOT DONE" ON THE FIRST LINE OF THE REPORT. NEVER WRITE "NOTHING FAILED" UNLESS EVERY STEP OF EVERY TASK WAS DONE.**
**EVERY PAGE ON THE SITE NOW MEETS THE SEO MACHINE TARGETS (CONTENT 70+, RATER 80+, FLESCH 55+) AND EVERY PHOTO IS THE NEW BRIGHT STYLE (DEAN, 18 NOV: "CHANGE ALL THE PHOTOS"). KEEP IT THAT WAY: EVERY NEW OR CHANGED PAGE, BLOG AND IMAGE MUST MEET THE SAME STANDARD, AND THE MONDAY CRAWL RE-RUNS THE MACHINE ON EVERY URL AND FIXES ANYTHING BELOW TARGET.**
**DO THE WHOLE JOB YOURSELF. ONLY HAND SOMETHING TO DEAN OR THE PA IF IT TRULY NEEDS HIS PHONE, ID, A CAPTCHA, OR A TOOL THIS RUN DOESN'T HAVE — AND SAY SO PLAINLY.**
**LOG RULE (Dean, 3 Dec): EVERY RUN ADDS ITS OWN DATED ENTRY TO THE LOG IN THIS DOC AND WRITES THE WHOLE DOC BACK. NEVER SKIP IT OR PARK IT IN A SEPARATE FILE BECAUSE THIS DOC IS LONG.** (4 Dec and 14 Dec: older Log entries condensed so the whole doc can be written back safely every run. Nothing Dean decided was dropped; full run detail is in the claude/k1-seo-run-*.md and claude/k1-backlinks-run-*.md docs and claude/k1-seo-machine-reports.md.)
**HOMEPAGE SHARE PICTURE (Dean, 11 Dec, angry: "where's the normal front page"): when the homepage link is shared (WhatsApp, Facebook etc.), the preview picture MUST be the original homepage banner https://www.k1removals.com/wp-content/uploads/2021/02/K1-Banner2.jpg (Yoast og_image + twitter_image on page 2, set 11 Dec). Never set any other share image, title or description on the homepage. A different preview picture made Dean think the front page had been changed.**

# K1 Removals SEO plan (master), updated 14 Dec 2026 (Monday SEO run)

Owner of K1: Dean. Claude runs all SEO, fully hands-off, and asks Dean only for things that need his login, phone or ID. Sign everything "K1 Removals". Reports go to Dean.
Site: k1removals.com (WordPress, Divi, Yoast).
Toolkit:
- SEO Machine (fork: github.com/eski2108/seomachine)
- K1 rules and context: Project doc `claude/k1-seo-machine-context.md`
- Directory pack: `claude/k1-directory-pack.md`
- Data: OpenSEO project 01452b52-e262-4841-b0e2-39be18987bdb (UK = locationCode 2826). The old id db8e151a... returns NOT_FOUND since 26 Nov. Google Search Console is connected (since 30 Oct: sc-domain:k1removals.com via info@k1removals.com), free through get_search_console_performance. NOTE 7 Dec: get_serp_results with plain string queries defaults to the US (2840): pass {keyword, locationCode: 2826, languageCode: "en"}. NOTE 14 Dec: scrape_page on a SERP google.com/goto link can hit Google's "verifying your request" page: scrape the competitor's own URL instead. get_search_console_performance by query caps at 1,000 rows: for the dashboard, also run it with a filter (query contains "removal") so no target keyword is missed.
- IndexNow: OpenSEO's submit_indexnow_urls fails (its project key isn't on the site, 4 Dec). Submit directly to https://api.indexnow.org/indexnow with the site key cba65cafa82341e68e6d8d7730106061 (served by the "K1 IndexNow Key" plugin).
- Dashboard: K1 SEO Dashboard https://claude.ai/artifact/SqREZHFQhtikxdXusTaJQ7 (artifact slug d1371a1e-8e4c-4f0b-838d-f7c43687aea8). Search Console sections are live; the Monday run appends the weekly target-keyword positions (history.json / keywords.json uploaded with upload_asset, then datasets/history and datasets/keywords updated with db_write: source url/name + updated). read_asset returns the current file as text only: rebuild it on disk and check its sha256 before appending.
- Screenshots: the site shows a "Please wait while your request is being verified" page to a fresh headless browser; load the pages in ONE browser context (first page passes, the rest follow) and wait for #main-content. Google map iframes render blank in the headless browser (not a fault).
- Fact checks from the cloud (11 Dec): WebFetch of gov.uk/nhs.uk URLs can need a permission the scheduled run can't get; curl of www.gov.uk, www.nhs.uk and www.bromley.gov.uk pages works.

## Hard rules (override everything else)
1. Professional removals company. NEVER write "man and van" or "man with a van" (also "man a van", "man & van", "man n van").
2. Never publish a street address, and never Dean's home address anywhere. Site-wide wording is phone, email and "serving London and the UK". Area pages may say K1 is based in Chiswick, West London, but new copy says "covering the whole of London, the rest of the UK and international moves" (Dean, 3-4 Nov). The schema map point is Chiswick W4. Avoid "Turnham Green" in new copy even as a place name (the compliance crawl flags it).
3. No prices, no cost tables.
4. Never invent reviews, ratings, review counts, awards, stats or claims. "Over a decade" / "more than 10 years" is CONFIRMED by Dean (26 Oct). Don't give an exact start year (e.g. "since 2013") until Dean confirms it.
5. Insurance: DO NOT mention insurance, insurance amounts or certificates anywhere (Dean, 2 Nov). Never "fully insured" or "uniformed". "Our vans" / "our crews" IS fine and preferred (Dean, 3 Nov).
6. Do not touch Google Ads.
7. IMAGES (Dean, 7 Nov): bright, glossy, advertising-style banners like the homepage: a smiling couple (or 2 crew in navy polos) carrying a colourful sofa or armchair on a sunny day, side-on, mid-step, with a real landmark of that area behind. Not dark/serious crew shots, not weird-looking AI, never drawn/cartoon. Figma generate_image (fileKey CrjFv8eh6RvFqxUh2KfzbW "K1 Removals banners", model gpt-image-2.5-sunburst, 2048x832) with the standard prompt in the run instructions. Check every image at 100% (both people really holding the furniture, hands, faces, no gibberish text, no duplicated landmarks); reject and regenerate otherwise. Upload as k1-removals-banner-<page>.jpg (~1792x768 JPEG, under 400 KB) with alt text. Never paste or draw logos or lettering onto vans, boxes or anything in a photo.
8. Outreach and backlinks: never use the "K1 Removals B2B Leads" sheet (Dean, 6 Nov).
9. NO DESIGN CHANGES WITHOUT ASKING DEAN (Dean, 7 Nov). Never change the homepage (page 2) at all unless Dean asks ("The original page is back. Just don't touch it."; text-only SEO inside the old layout was OK'd once on 9 Nov). This includes its Yoast share settings: the share picture stays K1-Banner2.jpg (Dean, 11 Dec). Never change the layout or photos of existing pages without his yes. Text and SEO fixes inside the existing layout are fine. New pages follow the Brentford layout (7120).
10. FULL SEO MACHINE PASS ON EVERY PAGE AND BLOG, NO SHORTCUTS (Dean, 18 Nov; gate G1-G5 added 27 Nov in the run instructions). Every run, for each new or rebuilt page and blog:
   a. research.md: keyword data (OpenSEO), live SERP (get_serp_results; pass queries as an array, with locationCode 2826), read the top 3 competitor pages, list gaps, written brief saved BEFORE drafting.
   b. write.md / rewrite.md / landing-write.md for the copy, covering the gaps within K1's rules.
   c. content_scorer.py (70+), seo_quality_rater (80+), readability_scorer, keyword_analyzer (use EXACT-phrase density), search_intent_analyzer, content_scrubber (call scrub_file(); its CLI only runs a self-test; it turns "GOV.UK" into "GOV. UK" and "police.uk" into "police. uk": revert those).
      Fixes each fresh clone needs: content_scrubber scrub() stats reset must include 'ai_phrases_replaced'; keyword_analyzer primary_analysis['keyword'] -> .get('keyword',''); readability needs cmudict: pip install cmudict --break-system-packages, then convert the package's data/cmudict.dict into /root/nltk_data/corpora/cmudict/cmudict ("WORD N PHONES" lines). landing_page_scorer: call score_landing_page(content,'seo','lead',meta_title,meta_description,keyword) from Python (its CLI scores a built-in sample). content_scorer's paragraph check splits on decimals and ".uk" (e.g. "60.7", "police.uk"): count real sentences before acting on it. (11 Dec: the two code fixes were pushed to branch fix/module-patches-2026-12-11 on the fork, not merged to main.)
   d. The four agents' Output Formats: seo-optimizer, meta-creator, internal-linker, keyword-mapper.
   e. optimize.md final pass and scrub.md, fix what they flag, re-score.
   f. Images checked at 100%; screenshots at 1366px and 390px next to Brentford 7120 after the LAST edit (cloud Playwright needs chromium.launch({proxy:{server:process.env.HTTPS_PROXY}})).
   g. Ticked checklists (write.md SEO/AI/Engagement, landing-write Required Elements, optimize Final Checklist, four agents) saved in `claude/k1-seo-machine-reports.md` BEFORE publishing.

## Baseline, 26 Oct 2026
Dean's tracker: 122 keywords tracked, 0 in the top 3, 2 in the top 10, 13 ranking at all. OpenSEO: 27 ranking, none on page 1, best #20 "removals brentford". Search Console (28 days to 27 Oct; data from 25 Oct): 1 click, 395 impressions, average position 29.6.

## Cleanup done 26 Oct (summary)
"Man with a van" removed (Bromley, house-insurance blog, Richmond/Kensington titles); footer street address removed (came back 27 Oct, removed again 28 Oct); unconfirmed insurance claims removed (later all insurance removed, rule 5); "10+ years"/"Open 24/7" badges removed; "Average cost to move a house" unpublished with a 301 to the cost-factors guide; llms.txt turned on.

## Targets (what we push)
- **Local (money):** removals + Chiswick, Acton, Ealing, Brentford, Hounslow, Isleworth, Twickenham, Kew, Richmond, Hammersmith, Fulham, Kensington, Shepherd's Bush, Putney, Barnes, Wandsworth, White City, Gunnersbury, Bromley, West London.
- **Big London terms (Dean, 2 Nov):** london removals / moving companies london (5,400/mo each), removal company / removal companies london (1,600), removals london (1,300), house removals london (880 on 4 Dec, KD 16), house movers london (880, KD 16), office removals london (390, KD 6). Head terms KD 23–33: slow background push.
- **Service hubs:** house removals London, office removals London, packing, removals and storage, piano removals London, flat removals London.
- **UK and international:** see the table below.
- **AI answers:** "best removal company in Chiswick / West London", "parking suspension moving house Hounslow / Ealing / H&F", "how to choose a removals company London", "international removals London to Spain".

## International keyword research, 2 Nov 2026 (OpenSEO, Google UK, monthly searches)
| Keyword | Searches/mo | KD | Ad CPC (USD) | K1 page |
|---|---|---|---|---|
| international removal companies | 880 | 11 | 22 | hub |
| international removals | 480 | 9 | 21 | hub |
| international movers uk | 260 | 11 | 25 | hub |
| international removals london | 30 | 1 | 37 | hub |
| removals to france (+ from uk 40) | 390 | 6 | 22 | live (4 Nov) |
| removals to spain (+ uk to spain 110, from uk 40) | 390 | 10 | 18 | live |
| shipping to australia from uk | 390 | 12 | 8 | live (Australia) |
| removals to australia | 320 | 7 | 24 | live |
| removals to germany | 320 | 0 | 18 | live (11 Nov) |
| removals to usa | 260 | 0 | n/a | live (18 Nov) |
| removals to netherlands | 210 (140 on 9 Dec) | 0 | 20 | LIVE 9 Dec (page 8469, /removals-london-to-netherlands/) |
| removals to new zealand | 210 | 2 | n/a | none (route NOT confirmed) |
| european removals (+ removals to europe 50) | 170 | 0 | 25 | live (2 Dec) |
| removals to portugal (+ from uk 20) | 140 | 0 | 13 | live (25 Nov) |
| removals to canada | 140 | 0 | n/a | none (no draft exists on the site, 9 Dec search; route not in Dean's confirmed list: ask before writing) |
| removals to ireland | 110 | 0 | 10 | none (confirmed, subcontracted) |
| removals to dubai | 90 | 0 | 29 | live |
Low KD everywhere: international is easier to rank for than the big London terms.
Moving abroad keywords (11 Dec): moving abroad from uk 720 (KD 7), moving abroad 590 (KD 16), how to move abroad from uk 210 (KD 5), moving abroad checklist 90 (KD 2), checklist moving abroad 70 (KD 0), leaving the uk checklist 20 (KD 8). Target: blog 7969.

Piano keywords (13 Nov): piano movers 880 (KD 5), piano removals 720 (KD 0), moving a piano 480, how to move a piano 390, piano removals london 320, piano movers london 260, how much does a piano weigh 170.
Moving-house keywords (4 Dec): moving house checklist 6,600 (KD 4; post 7802), house removals 2,900 (KD 30), moving house tips 720 (KD 4; post 7092), things to do when moving house 590 (KD 6), how to move house 390 (KD 20), moving house stress 260 (KD 9), home removals london 170, moving day checklist 140.
Flat keywords (11 Dec): flat removals london 70 (KD 0), flat removals 70 (KD 0), moving flat london 30 (KD 4), flat movers london 20, flat removal london 10. Target: /removals/flats/ 5930.
Bromley keywords (14 Dec): removals bromley / removal companies bromley / removal company bromley / bromley removals / removals in bromley 390 each (KD 0, CPC ~$12.6), house removals bromley 50. Target: /areas-covered/bromley-removals/ 5008.
Where-to-live keywords (14 Dec): best areas to live in london 2,900 (KD 0), best places to live in london 2,900, nice places to live in london 2,900, nice areas to live in london 1,300, safest places to live in london 390, where to live in london 320, safest areas to live in london 170. Target: blog 2377.

## Posting schedule (three-track rotation since 4 Nov)
Three runs a week, Monday, Wednesday and Friday at 06:47 (London). Money page: Wednesday international, Friday big London terms / service hubs, Monday local area. Every run also does one blog post, backlinks and listings (check earlier submissions, 1–2 new listings, 1–2 outreach emails from info@k1removals.com after checking in:sent, replies answered), and a report to Dean. Mondays: rankings, dashboard, compliance crawl. Fridays: technical and AI check. Tuesday/Thursday: backlinks runs. Monthly report on the 26th.

## SEO MACHINE CATCH-UP QUEUE — ALL DONE 18 NOV
All 24 listed pages and blogs got the full pass on 18 Nov, then 14 more the same day, then every live URL reached the targets. Still open: none (house-insurance-when-moving is a draft with a 301 to the moving checklist).

## Work queue: International (Wednesdays)
Done: hub 5980 (3 Nov), France 7975 (4 Nov), Germany 1018 (11 Nov), USA 8099 (18 Nov), Spain/Australia/Dubai refreshed (18 Nov), Portugal 1045 (25 Nov), European removals 1035 (2 Dec, /removals-london-to-europe/), NETHERLANDS 8469 (9 Dec, /removals-london-to-netherlands/).
NEXT (Wed 16 Dec): Ireland page (Dean confirmed 2 Nov; subcontracted, so don't claim K1's own crews do the move), or refresh the international hub 5980 from Search Console ("international removals uk to usa" 73 imp at 26.6, "removals to usa" 152 at 39.3, "removals to dubai" 158 at 30.8). Canada: no draft exists and the route isn't confirmed: ask Dean first.
Later: New Zealand and Italy: routes not confirmed, don't write.
Method for country pages: copy a country page (e.g. Portugal 1045 / Germany 1018) with WP-CLI "post create --from-post" or the Duplicate Page plugin, parent 0, slug removals-london-to-<country>, replace text block by block; run "wp yoast index --reindex --skip-confirmation" after publishing if the canonical shows ?page_id=.

## Work queue: Big London terms / service hubs (Fridays)
Done: office hub 4556 (6 Nov), homepage text (9 Nov, Dean's OK), piano 1448 (13 Nov), house hub 4461, storage, packing, flats, student (18 Nov), West London 8416 (20 Nov), shredding 8440 (27 Nov), HOUSE REMOVALS LONDON REFRESH 4461 (4 Dec; rebuilt on the Brentford layout the same day with Dean's yes), FLAT REMOVALS LONDON REFRESH 5930 (11 Dec, text only in the existing layout; broken process tab 1 repaired).
Queue finished: Fridays now refresh hubs from Search Console data, one per run, text only inside the existing layout. NEXT (Fri 18 Dec): office removals london refresh on /removals/office/ 4556 ("office removals london" now 17.5 on 11 imp; "office removals west london" 80 imp at 45.7; "west london office removals" 41 at 41.9). Then: student removals london (182 imp at 22.2 on the student page), packing services london (5944), piano ("piano removals london" 121 at 44.7, "piano removal" 28 at 17.1).
Design note (not changed, rule 9): the flats page uses the older service-page layout (no services grid, areas grid or quote form like Brentford 7120). If Dean wants, it could be rebuilt on the Brentford layout like the house hub on 4 Dec: ask first. Same for the Bromley page 5008 (14 Dec note); its green "Book a Free Survey" box also shows its links green-on-green (pre-existing style).

## Work queue: Local area pages (Mondays)
All new/rebuilt area pages done (Hounslow, Twickenham, Kew, Barnes, Putney, Notting Hill, Wandsworth, White City, Gunnersbury, Isleworth, Bromley, Brentford 30 Nov). From 23 Nov Mondays improve existing area pages from Search Console striking-distance data, full pass, one per Monday. DONE 7 Dec: Ealing 6179. DONE 14 Dec: BROMLEY 5008 (/areas-covered/bromley-removals/, text only; map changed from the Chiswick business pin to a Bromley area map). NEXT Mon 21 Dec: Twickenham 7907 ("removals twickenham" 108 imp at 35.5, "removal company twickenham" 29 at 34.5, "twickenham removals" 27 at 42.1) or Hounslow 7893 ("removals hounslow" 57 at 29.7, "removal company hounslow" 23 at 21.8) or Brentford ("removals brentford" 165 at 17.8, "removals and storage brentford" 51 at 19.4: closest to page 1). Then Chiswick, Acton, Kensington, Fulham, Richmond, Shepherd's Bush; or a new area Dean wants (Chelsea, Clapham, etc.). Check each area page's map embed: older pages may still carry the Chiswick business pin (fix to the area's own map, as on Bromley).

## Blog queue (one per run; match the day's track where possible)
Done: parking suspensions by borough 7804, how to choose a removals company 7936, moving house checklist London 7802, moving abroad checklist 7969, office move checklist 1732, removal van sizes 5851, shipping furniture to Australia 7977, Germany guide 8071, storage between completion dates 8064, how long a house move takes 4091, new-build flat 8089, moving a piano 8078, shipping furniture to the USA 8101, business records 8442, moving house with a cat 8449, Netherlands guide 8458, Portugal guide 8434, moving house tips 7092 (4 Dec, rewrite), MOVING FROM LONDON TO MANCHESTER 7788 (7 Dec, rewrite), MOVING TO THE USA FROM THE UK 7761 (9 Dec, rewrite), MOVING ABROAD FROM THE UK 7969 (11 Dec, rewrite), BEST AREAS TO LIVE IN LONDON 2377 (14 Dec, major rewrite, URL kept /blog/nice-places-to-live-in-london-by-region/; old unsourced house-price and crime figures removed).
Don't duplicate: France guide 7759, Spain step-by-step 7926, parking notice periods for all 33 councils 7978, rented flat 7765 (7809 merged into it), relocating to London guide 6996, best areas 2377 (the "nice places 966" in older notes was this post).
Ideas: moving with children in London: schools and timing; "is brentford a nice place to live" (140/mo, KD 0); strengthen 7802 for "moving house checklist" (6,600/mo, KD 4); removal van sizes 5851 ("luton van capacity" cluster ~200 imp at 32-81); "college removals london" / student cluster; Portugal guide 8434 ("moving to portugal from uk" 44 imp at 27.9); a Dubai guide refresh ("removals to dubai" 158 at 30.8).
Overlap to sort later: /blog/parking-suspension-moving-day-london/ (7598), 7804 and 7978 cover similar ground; they link to each other; consider merging 7598 with a 301. Packing tips 7600 vs moving house tips 7092: different intents (packing only vs whole move); keep linked.
Scheduled/old drafts: never publish the 2022-2024 drafts as they are (many contain "man with a van", Turnham Green, price tables). Ealing draft 6454 (/areas-covered/ealing-removals/, 301 to the live page) and old Ealing drafts 4499/4280/3125: leave as drafts.

## Contact page
Live since 29 Oct (K1 Quote Page plugin): see `claude/k1-contact-form-redesign.md`. FIXED 4 Dec: the insurance lines and "Based in Chiswick" from the K1 Quote Page plugin are now replaced on the live page by a small plugin "K1 Copy Fixes" (plugins/k1-copy-fixes; deactivate to undo). Hours set 4 Dec: Monday to Friday, 9am to 5:30pm. Still open from Dean: which CRM K1 uses.

## Dean's jobs (only these)
1. Google Business Profile: the NEW service-area profile is VERIFIED (18 Nov). The OLD unverified pin at Turnham Green Terrace still shows; merge requested (cases 4-2193000042291 and 7-8725000041660). DEAN, 4 Dec: says the Google profile is already sorted. Stop listing it as a job for him or asking about it. Google removed a GBP post on 1 Dec ("13 years" wording, unconfirmed): repost without the year.
2. Ask every customer for a Google review (weekly reminder in reports). Don't quote the star rating or review count on the site (rule 4).
3. Confirm the exact year K1 started trading (ZipLeaf shows July 2016 = current company's incorporation).
4. ~~Contact page plugin text~~ DONE 4 Dec (K1 Copy Fixes plugin).
5. Shredding: how is it done (on-site or collected, which company, BS EN 15713, certificate of destruction)?
6. ~~Office hours~~ SET 4 Dec: Monday to Friday, 9am to 5:30pm, closed Saturday and Sunday. Done: contact page, Business Magnet. Still to change (blocked from the cloud, PA job): Cylex, Yelp.
7. Phone/SMS codes, CAPTCHAs and PA jobs from the directory pack (Europages, Fyple, Opendi from a phone, Bizify call, Hanger Hill form, Londoner In Sydney DM). Whito done and LIVE (12 Dec); optional free Whito login offered by email 13 Dec (PA).
8. Reconnect the www.k1removals.com connector when it drops (runs fall back to the saved login in the run instructions; the login is NOT in any project doc or memory).
9. Claim the Trustpilot page; claim removalreviews.co.uk (2.3 stars from 9 reviews).
10. Design OKs: still open: old images flagged 18 Nov on Spain/Dubai heroes and some blog images. NEW 14 Dec: the featured photo on the best-areas blog (media 8275, Primrose Hill, yellow armchair) shows the Shard twice in the skyline: replace with a new bright photo if Dean says yes. Optional: rebuild the flats page and the Bromley page on the Brentford layout.
11. Optional: install the Claude GitHub app on eski2108/seomachine (push access); turn on "Require this computer" for the backlinks task if he wants runs to use his Chrome.
12. Companies House (from the inbox, 3-4 Dec): the new person with significant control (Sean Thompson) must verify his identity by 16 December 2026 or ask for an extension.
13. (11 Dec) Confirm the two Google "new sign-in" alerts on info@k1removals.com on 10 Dec (Samsung SM-S928B phone 08:39 UTC, Linux device 14:44 UTC) were him or the PA.

## Log (condensed; newest last)

**26 Oct - 30 Nov 2026** (full notes in the older run docs)
- 26 Oct baseline and cleanup. 28 Oct-30 Nov: area pages Hounslow 7893, Twickenham 7907, Kew 7930, Barnes 4779, Putney 4703, Notting Hill 7811, Brentford 7120 (rebuilt 30 Nov); hubs: international 5980, office 4556, piano 1448, house 4461, storage, packing, flats, student, West London 8416, shredding 8440; countries France 7975, Germany 1018, USA 8099, Portugal 1045; blogs 7804, 7936, 7969, 7977, 1732, 4091, 8064, 8071, 8078, 8089, 8101, 8434, 8442, 8449, 5851. Search Console connected 30 Oct.
- Dean decisions kept in the rules above: three-track rotation and international/big London terms (2 Nov); no insurance mention (2 Nov); whole-of-London wording and "our vans/crews" (3-4 Nov); no paid tools, CAPTCHA rule, directory addresses and accounts (4 Nov); no logos/lettering on photos (6 Nov); never touch the homepage, no design changes without asking, bright banner style (7 Nov); login saved only in the run instructions (11 Nov); full SEO Machine pass, rule 10 (18 Nov; G1-G5 gate 27 Nov); all photos to the bright style (18 Nov); Figma file CrjFv8eh6RvFqxUh2KfzbW (20 Nov).
- Monthly report 26 Nov: https://claude.ai/artifact/8XxV4WHT8c23dN1hwB6439 (OpenSEO 36 ranking; Search Console 27 Oct-23 Nov 24 clicks, 5,790 impressions). 30 Nov: Search Console 23 clicks, 7,157 impressions; OpenSEO 43 ranking, first top-10 keyword.

**1-11 Dec 2026** (full notes in claude/k1-backlinks-run-1dec.md, k1-seo-run-2dec.md, k1-backlinks-run-3dec.md, k1-seo-run-7dec.md, k1-seo-run-9dec.md, k1-seo-run-11dec.md and k1-seo-machine-reports.md)
- 2 Dec: LIVE European removals 1035 + blog 8458 (Netherlands). Facts: GB pet AHC 6 months onward; no GB-held EU pet passports into the EU from 22 Apr 2026; EES live 10 Apr 2026; don't mention ETIAS dates. Nextdoor fixed. Google removed a GBP post ("13 years").
- 3 Dec: Dean (angry the Log was in a separate file): LOG RULE added.
- 4 Dec: LIVE house removals London 4461 (rebuilt on the Brentford layout the same day with Dean's "Do it all") + blog 7092 tips. Contact page fixed (K1 Copy Fixes plugin); hours Mon-Fri 9am-5:30pm. Dean: Google profile sorted, stop raising it. Companies House PSC (Sean Thompson) to verify by 16 Dec.
- 7 Dec: LIVE Ealing 6179 (text only) + blog 7788 London to Manchester. Search Console 7 Nov-4 Dec: 21 clicks, 10,168 impressions; OpenSEO 43 ranking, 1 in top 10, 7 in top 20. Crawl 98 URLs clean. Outreach: Brentham Society, Pitshanger CA (replied 8 Dec: declined newsletter; thanked).
- 8 Dec (backlinks): Southfields Grid RA, Swedish School Barnes emailed.
- 9 Dec: LIVE Netherlands 8469 (new) + blog 7761 USA. Outreach: Moving to the UK, Kew College Prep.
- 10 Dec (backlinks): Brentford Voice follow-up; Camberwell Society, International School of London (wording to watch: Ealing notice), Deutsche Schule London emailed. PA (outside runs): Whito claim, Business Directory List 4704, The UK Business Directory LIVE.
- 11 Dec: LIVE flats 5930 (text only, tab 1 repaired) + blog 7969 moving abroad from the UK. Friday tech check clean. Follow-ups MESS, Hammersmith BID, BABC; Barbican Association emailed. Whito claim confirmed. LATER, DEAN (angry, WhatsApp preview of the homepage showed a crew-and-van photo): homepage not changed; the Yoast share image was set back to K1-Banner2.jpg with Dean's yes; rule added at the top.

**14 Dec 2026 (Mon) SEO run** (full detail in claude/k1-seo-machine-reports.md and claude/k1-seo-run-14dec.md)
- WordPress: the www.k1removals.com connector WORKED (Yoast, media, WP-CLI); content pushed through the REST login method.
- G1-G5 gate: all 10 playbook files opened in full 12:43-12:45 UTC; both briefs saved 12:47 UTC BEFORE drafting (research/brief-removals-bromley-2026-12-14.md, research/brief-best-areas-to-live-in-london-2026-12-14.md); ticked checklists saved to claude/k1-seo-machine-reports.md at 12:52 UTC BEFORE either URL changed (12:52-12:53 UTC).
- LIVE (refreshed in place, text only, same layout/banner): Removals Bromley, https://www.k1removals.com/areas-covered/bromley-removals/ (page 5008). Why: "removals bromley" 302 impressions at 38.9 (biggest local query), 390/mo KD 0; not in live UK top 20. Verified Bromley Council rules (3 working days, up to 10 bays, 14 days, reapply up to 4 weeks, council may visit, yellow signs; dispensation 1 working day). New H2s: House Removals Bromley by Home Size, Choosing a Removal Company in Bromley, Removals Bromley in Practice (2 framed examples), Moving Out of Bromley; FAQs 5 -> 7. Map changed from the Chiswick K1 business pin to a Bromley area map. Title "Removals Bromley | Removal Company BR1 to BR7 | K1" (50), description 152, focus "removals bromley". Scores: content 89.2 / rater 88.2 / Flesch 68.5 / exact density 0.59% / landing 53.2 (rule 4/9 clash).
- LIVE (major rewrite, URL kept): blog "Best Areas to Live in London: A Practical Guide by Lifestyle", https://www.k1removals.com/blog/nice-places-to-live-in-london-by-region/ (post 2377). Why: ~110 Search Console queries, ~800 impressions at 10-45; "best areas to live in london" 2,900/mo KD 0; OpenSEO already ranks it 12-26 for several 2,900/mo variants. Answer-first, Key Takeaways, at-a-glance table, families / young professionals / safest (Richmond 60.7 offences per 1,000 in 2024 Met data, Kingston 2nd) / by region / how to choose / moving by borough (notice periods), 3 framed examples, 6 FAQs + FAQPage schema. Title "Best Areas to Live in London: Guide by Lifestyle | K1" (53), description 151. Old unsourced house prices and crime claims removed. Featured 8275 kept, alt updated; FLAGGED to Dean (Shard appears twice). Scores: content 92.2 / rater 94.2 / Flesch 66.5 / exact density 0.49% (cluster 0.78%). No YouTube embed (no verified official video).
- Live checks: titles, descriptions, canonicals correct; compliance 0 hits on both; 65 links all 200 except police.uk, tfl.gov.uk and cookiedatabase.org (403 to scripts only); FAQPage JSON-LD on the blog; screenshots 1366/390 next to Brentford 7120 after the last edit: Bromley keeps its own older layout, new sections sit inside the existing modules, nothing broken; blog matches recent posts. IndexNow 200 (2 URLs).
- RANKINGS (Monday): Search Console 14 Nov-11 Dec: 21 clicks, 12,643 impressions (last week 21 clicks, 10,168; impressions +24%). OpenSEO (UK organic): 58 ranking (43 last week), 0 in the top 3, 1 in the top 10 ("how do i move to the usa from uk" #10), 8 in the top 20 (new: "moving from london to manchester" #11, "best places to live in england near london" #12, "how to move to america from uk" #13, "nice place to live in london" #17). Search Console movers vs 7 Dec: office removals london 25 -> 18, house removals london now 26 (new), removals ealing 30 -> 29; unchanged: brentford 18, barnes 22, twickenham 36, west london 37, moving abroad from uk 20; piano 43 -> 45, international removals london 42 -> 44. Dashboard updated (history + keywords, 14 Dec rows).
- COMPLIANCE CRAWL: all 99 sitemap URLs fetched (real content): 0 hits for man and van, street address, insurance wording, uniformed, 24/7, prices, banned photo. Only "National Insurance" on the moving-home checklist (not a K1 claim). The house-price figures that used to be in the area guide are gone (rewritten). No future posts. Footer layout 97/5917 clean (map is a Chiswick W4 area query).
- BACKLINKS: replies from outreach contacts: none; no bounces. FOLLOW-UPS SENT (the one allowed each, in the threads): Teddington Society, Charente Limousine Exchange, Dulwich Society (Jane), Brixton Society. NEW OUTREACH SENT (checked in:sent first): The Chislehurst Society (admin@chislehurst-society.org.uk, the general office address on its contact page) and Copers Cope Area Residents' Association, Beckenham (chairman@coperscope.org.uk, from Bromley Council's community directory); both: refreshed Bromley page + 33-council table. Follow-ups due from 24 Dec. LISTINGS: Whito LIVE (Whito's email 12 Dec: https://whito.co.uk/removal-companies/k1-removals/; page blocks cloud fetches). No new listing submitted by this run (no Chrome; known free directories blocked from the cloud).
- Inbox, not for these runs: an insurance broker's reply about employer's liability (Apex Insurance Brokers, 14 Dec), tenders (Hillingdon RFX1000213 closing date changed; ProcurePublic saved form; Source East Midlands task for Sean Thompson), Render memory warning (k1-crm-api), Gumtree data-security notice (change the Gumtree password), a PayPal "additional info" email addressed to Paul Jones, Xero trial expired.
- OpenSEO credits: 6,991 at the start, 6,891 at the end (100 used, under the 150 cap).
