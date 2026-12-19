# The Commons Wire: English-first, with Bangla editions

Scope (owner decision, 9 December 2026): The Commons Wire publishes working-class political news only: reporting, news analysis, editorials and opinion on current politics, fact-checks and labelled satire. Research essays, critiques of books and essays, and history go to East Bengal Renaissance (https://hkikramul.github.io/east-bengal-renaissance/); natural science goes to East Bengal Bijnan Parishad (https://hkikramul.github.io/bijnan-parishad/). Pieces moved out leave a forwarding page at their old URL.

Use relative internal links (`../style.css`, not `/style.css`) so the site keeps working at its free GitHub address and in archive copies; `python3 scripts/portable_links.py` converts any root-relative links and `--check` lists them. See PRESERVATION.md.

After publishing, moving or retiring any page, run `python3 scripts/build_seo.py` to rebuild sitemap.xml, feed.xml, robots.txt and the NewsArticle structured data, and commit the result with the article.

Before build_seo.py, run `python3 scripts/build_share_cards.py` to make the page's own 1200x630 share card in assets/share/ (build_seo.py keeps an editor-set og:image). It needs Python Playwright and Chrome. Fonts are self-hosted in assets/fonts/ (Source Serif 4 and Inter for Latin, Noto Serif and Noto Sans Bengali for Bangla, all SIL OFL) and declared at the top of style.css; do not link third-party font services.

The Commons Wire publishes in English as its primary edition. Since December 2026 the owner has approved Bangla editions: when the owner asks for an article in both languages, publish a full Bangla version alongside the English one. Do not add a Bangla version on your own initiative, and do not add a site-wide language selector.

Bangla edition rules:
- Path: `/bn/<section>/<slug>-bn.html`, matching the English `/<section>/<slug>-en.html`. Use `lang="bn"` on the Bangla page and `lang="en"` on the English page.
- Each version links to the other near the top (article masthead and meta line) and in the sources note, and both carry `<link rel="alternate" hreflang="en|bn">` tags. Each page's canonical URL is its own.
- The Bangla page uses the same banner, sources, visual and corrections as the English one, with Bangla labels, captions and text equivalents. Keep source titles in their original language. Mark any Bangla translation of an English quotation as The Commons Wire's translation; never present it as an official translation.
- Homepage: one listing per article, in English, with a secondary "বাংলায় পড়ুন" link to the Bangla version.
- Legacy `/bn/` pages that currently redirect to English stay as redirects unless the owner asks for a Bangla version of that article.

Write clear, conventional English for an international readership, and clear, standard Bangla (cholito bhasha) for the Bangla edition. Preserve accurate source titles, names, quotations and terms in their original language when needed for evidence or attribution, with an explanation where useful. Keep every page independently readable without JavaScript, use the correct `lang` attribute, and maintain metadata, canonical URLs and accessible navigation.

For all new publication content, assign one clear banner—Reporting, Analysis, Editorial, Opinion, Fact-check or Satire—and use it consistently in the article, its Bangla edition if any, and the homepage listing. Follow the definitions on /editorial-standards.html. Prepare publication copy with visible sources, accurate metadata and an accessible reading experience. Do not imply field reporting, interviews or community participation that did not take place.

## Design follows international standards; writing follows our method
Standing owner rule (10 December 2026). Design, layout, typography, navigation, visuals and accessibility follow established international newsroom and web practice: the conventions of major international publications such as Reuters, the BBC and The Guardian, WCAG 2.2 AA accessibility, responsive mobile-first layout, clear typographic hierarchy, and semantic HTML. Do not invent house design rules that depart from that practice, and do not add structural elements (boxes, cards, diagrams, banners) by formula. The writing itself, its questions, framing, sourcing and argument, follows this publication's own editorial methodology as set out in this file.

## Visuals: international newsroom practice
A visual is not required in any article. Follow common practice at international newsrooms such as Reuters, the BBC and The Guardian: use a visual only when it gives information or understanding that the text alone cannot give as well. Never add a diagram, flowchart, framework box or decorative card to satisfy a rule or to fill space.
- Appropriate: sourced data charts and tables of figures; timelines or chronologies when a piece depends on many dated events; maps; fact-check tables that compare specific claims with the record; authentic, credited or licensed photographs and archival images; diagrams of a real mechanism, study design, or legal or administrative procedure in science, technology and policy explainers.
- Not appropriate: generic flowcharts of an argument or of "how X leads to Y"; conceptual frameworks, lists of questions or principles drawn as graphics; decorative headline or quote cards; summary boxes that repeat the text. Put such content in prose or an ordinary list.
- Editorials, opinion, satire and short news pieces normally carry no in-body visual.
- When a visual is used: identify source, units, population, dates, uncertainty and limits; label a conceptual diagram as conceptual; give alt text or a text equivalent (WCAG 2.2); localize labels and captions in every edition; no AI-generated photography. Use /assets/editorial-visuals.css and a figure with class editorial-visual and data-editorial-visual naming the type. Every language edition carries the same visuals.

Follow docs/editorial-workflow.md. Prepare the editions, cross-link them, check mobile reading and accessibility, then publish on request. Produce short social and Substack copy and a photocard when requested or useful; do not publish to external platforms without a request. Maintain the existing low-frequency editorial schedule. Never interpret this workflow as permission to generate or publish articles independently.

For the legacy archive, preserve English URLs and content unless a substantive revision is requested. Former Bangla edition URLs redirect to their corresponding English page; replace a redirect with a real Bangla page only when the owner asks for that article in Bangla. Keep sources, credits, dates, corrections and substantive update notes. Do not report a page as revised without making the actual change.

## Standing free-expression and safety standard

Apply this as a standing editorial and community-participation filter across East Bengal Renaissance, East Bengal Bijnan Parishad and The Commons Wire. Keep the publications' positions and editorial classifications transparent; openness to participation is not endorsement of a participant's views.

- Welcome good-faith disagreement, pointed criticism, questions and competing political, religious and social viewpoints. Do not exclude, reject or block a participant solely because they hold fascist or fascist-enabling views, or because an account is new, pseudonymous, private or locked. Consider participation case by case where safety or context requires it.
- Distinguish pseudonymity from impersonation or deception. Do not treat privacy alone as evidence of bad faith.
- Moderate conduct rather than viewpoint: threats of violence, calls or coordination for violence, targeted harassment, stalking, doxxing, impersonation, spam, coercion and block-evasion are grounds for removal or blocking. Do not equate sharp criticism, satire or offensive political disagreement by itself with a threat or harassment.
- Prefer evidence-led counterspeech to ideological exclusion. Critique specific claims, actions, organizations and policies; do not use “fascist” as a free-floating insult or label a person or group without explaining the evidence and criteria.
- Protect readers' ability to speak and respond, while making clear that a participant's presence is not an endorsement and that editorial platforms may remove conduct that breaches their published safety rules.
- When explaining U.S. free-speech principles, distinguish the First Amendment's limits on government from a private account's or publication's moderation choices. Do not claim the First Amendment guarantees a right to post on a private account.
- The line “I disapprove of what you say, but I will defend to the death your right to say it” is Evelyn Beatrice Hall's 1906 summary of Voltaire's attitude, not a verified verbatim Voltaire quotation. Attribute it accurately or paraphrase the principle without quotation marks.

Use this standard in future writing and revisions. Do not mass-rewrite unrelated historical content or turn a personal moderation preference into a site's public policy unless the user asks for that publication-level change.


## Indigenous-centred historical and anthropological analysis

Apply this filter to historical, anthropological, and Indigenous-related writing across East Bengal Renaissance, East Bengal Bijnan Parishad, and The Commons Wire. Use this guiding principle: “Study Indigenous history through the changing relations among land, labour, culture and state power, while allowing the people whose history is being studied to shape the questions, interpretation and use of the research.”

- Treat Indigenous peoples as diverse, changing political communities, not as timeless, isolated cultures or only as victims. Do not assume a single Indigenous worldview or speak for a whole community.
- Trace how land, labour, livelihood, customary institutions, culture, and state power interact and change over time. Identify who controls resources and decisions, who benefits, who bears costs, and how communities exercise agency.
- Where feasible, let community members and Indigenous scholars help shape research questions, source interpretation, terminology, and how findings are used. Respect community protocols, privacy, knowledge restrictions, and a community’s right to decline participation or sharing.
- Read state, colonial, legal, census, and administrative records critically and alongside community histories, oral accounts, languages, place names, customary practices, and other relevant sources. Identify gaps and unequal conditions of record-making; corroborate factual claims and distinguish evidence from interpretation.
- Do not reduce culture, spirituality, kinship, or customary law to economics alone; analyze how they shape social relations and material life. Do not assume that recognition of an identity by itself proves a specific land title, legal conclusion, or political claim.
- Name communities as they identify themselves where that information is available; explain contested state categories and relevant legal distinctions accurately. Preserve internal differences of class, gender, generation, region, religion, and political opinion.
- Apply this filter only where relevant. Do not insert generic Indigenous-history language into unrelated articles or use it as a substitute for sourcing, fact-checking, or consultation.

## Standing grassroots editorial priority (18 December 2026)

The wider publication network centres on community life in the Bengal delta: sustainable agriculture, land, water and river rights, ecosystem stewardship, cooperative livelihoods, history from below, philosophy, labour and evidence-based policy. East Bengal Renaissance is the central emerging think tank; East Bengal Bijnan Parishad is the science publication. The Commons Wire contributes independent political journalism on how public decisions affect working people, including farmers, fishers, agricultural labourers and other rural and urban communities. Cover voluntary local cooperation, social movements and government policy as news, not as a promotional campaign. Protect participants’ consent and privacy; never claim field reporting, partnerships or community outcomes that have not occurred. Test claims by evidence and seek right of reply, including for affiliated projects. Continue English-first publication, preserve archive URLs and publish only on the owner’s request. No new publication quota or reworking of unrelated archival pieces is authorized.

## Standing visual identity: a quiet Bengal-delta reading environment (18 December 2026)

Keep the publication network and professional pages restful and readable: warm paper, subdued river greens and blue-greens, soft clay and meadow accents, generous reading space, restrained editorial typography, thin rules and accessible contrast. Use clear link and focus states, responsive layouts, real language labels and minimal visual competition. Avoid decorative numbering, aggressive color bands, unnecessary badges, motion, autoplay and third-party tracking or media auto-loading. Preserve authentic imagery, original data/visual semantics, existing accessible controls, dark-mode preferences, logos, archives, metadata and each publication’s distinct scope. Use licensed authentic locally hosted photography only when it is useful and available, not simulated documentary imagery. Do not add new copy merely for decoration. This is a visual direction, not permission to alter the evidence, delete archives, recolor charts indiscriminately, or change the function of research dashboards.
