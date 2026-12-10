# The Commons Wire: English-first, with Bangla editions

Scope (owner decision, 9 December 2026): The Commons Wire publishes working-class political news only: reporting, news analysis, editorials and opinion on current politics, fact-checks and labelled satire. Research essays, critiques of books and essays, and history go to East Bengal Renaissance (https://hkikramul.github.io/east-bengal-renaissance/); natural science goes to East Bengal Bijnan Parishad (https://hkikramul.github.io/bijnan-parishad/). Pieces moved out leave a forwarding page at their old URL.

After publishing, moving or retiring any page, run `python3 scripts/build_seo.py` to rebuild sitemap.xml, feed.xml, robots.txt and the NewsArticle structured data, and commit the result with the article.

The Commons Wire publishes in English as its primary edition. Since December 2026 the owner has approved Bangla editions: when the owner asks for an article in both languages, publish a full Bangla version alongside the English one. Do not add a Bangla version on your own initiative, and do not add a site-wide language selector.

Bangla edition rules:
- Path: `/bn/<section>/<slug>-bn.html`, matching the English `/<section>/<slug>-en.html`. Use `lang="bn"` on the Bangla page and `lang="en"` on the English page.
- Each version links to the other near the top (article masthead and meta line) and in the sources note, and both carry `<link rel="alternate" hreflang="en|bn">` tags. Each page's canonical URL is its own.
- The Bangla page uses the same banner, sources, visual and corrections as the English one, with Bangla labels, captions and text equivalents. Keep source titles in their original language. Mark any Bangla translation of an English quotation as The Commons Wire's translation; never present it as an official translation.
- Homepage: one listing per article, in English, with a secondary "বাংলায় পড়ুন" link to the Bangla version.
- Legacy `/bn/` pages that currently redirect to English stay as redirects unless the owner asks for a Bangla version of that article.

Write clear, conventional English for an international readership, and clear, standard Bangla (cholito bhasha) for the Bangla edition. Preserve accurate source titles, names, quotations and terms in their original language when needed for evidence or attribution, with an explanation where useful. Keep every page independently readable without JavaScript, use the correct `lang` attribute, and maintain metadata, canonical URLs and accessible navigation.

For all new publication content, assign one clear banner—Reporting, Analysis, Editorial, Opinion, Fact-check or Satire—and use it consistently in the article, its Bangla edition if any, and the homepage listing. Follow the definitions on /editorial-standards.html. Prepare publication copy with visible sources, accurate metadata and an accessible reading experience. Do not imply field reporting, interviews or community participation that did not take place.

## Visual journalism and sustainable editorial workflow
Every substantive English article must have at least one meaningful, accessible, in-body explanatory visual: process diagram, evidence map, timeline, comparison, conceptual illustration, or a sourced data chart. Choose the form based on the article, never add decorative graphics merely to satisfy a check. Use semantic HTML/CSS or accessible SVG for editorial diagrams, with clear English labels, title, caption and a textual equivalent; use real, credited or licensed photography when relevant. No AI-generated fake photography. Data graphics must identify source, units, population, dates, uncertainty and limits where applicable. Conceptual diagrams must be labeled as conceptual rather than empirical or proven causal models. Preserve author attribution, quotations, archival photographs, citations and meaning. Do not silently edit third-party writing or fabricate translations or data.

Use /assets/editorial-visuals.css and a figure with class editorial-visual (and data-editorial-visual specifying type). Follow docs/editorial-workflow.md. Prepare the English article and its visual, cross-link both, check mobile reading and accessibility, then publish on request. Produce short social and Substack copy and a photocard when requested or useful; do not publish to external platforms without a request. Maintain the existing low-frequency editorial schedule. Never interpret this workflow as permission to generate or publish articles independently.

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
