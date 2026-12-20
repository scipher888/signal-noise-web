# Executable audit, Daily State of AI 2026-12-20

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 83 | 16 | 41 | 0 |
| takeaways | 17 | 6 | 1 | 0 |

## Sources
- `primary-mitnc-no-claude-license-backlash`: [MIT + NO CLAUDE License (MITNC-1.0): MIT-style permissive terms for everyone except Anthropic, PBC](https://github.com/the-shop/mitnc) (sha256 f5b5933e841a…)
- `primary-mitnc-no-claude-license-backlash-2`: [Cancel Claude and Keep AI Research Open](https://dumpclaude.com/) (sha256 62eccae3ba6f…)
- `primary-safety-departures-whistleblowers-metr`: [Former employees say OpenAI and Anthropic prioritized winning over safety](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety) (sha256 20490eb310de…)
- `primary-openai-bsd-rank-conjecture-preprint`: [The rank conjecture of Birch and Swinnerton-Dyer for elliptic curves over Q (December 19, 2026)](https://github.com/openai/math/tree/82134501e62799757b9ca899d24403885c3dd1bf/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026) (sha256 90b57d296c22…)
- `primary-claude-api-rates-quota-deepseek`: [Don’t Pay Claude API Rates](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html) (sha256 5722a42f8d29…)
- `primary-claude-api-rates-quota-deepseek-2`: [DeepSeek V4.1 Flash uncensored (abliterated) API pricing](https://compute.cheap/models/deepseek-v4-1-flash) (sha256 fa1c38f5ae35…)
- `x-dummerspast39`: [X post by @dummerspast39 (Binkg)](https://x.com/dummerspast39/status/2134432173461582298) (sha256 43e44b21509f…)
- `x-tquietengineer`: [X post by @tQuietEngineer (The Quiet Engineer)](https://x.com/tQuietEngineer/status/2134519295443140846) (sha256 67b026b70b2a…)
- `x-texhnogatsby`: [X post by @texhnogatsby (Arron Knight)](https://x.com/texhnogatsby/status/2134416642524553638) (sha256 ab5412b62892…)
- `x-natolambert`: [X post by @natolambert (Nathan Lambert)](https://x.com/natolambert/status/2134323421626404967) (sha256 a9674b82bb91…)
- `x-fchollet`: [X post by @fchollet (François Chollet)](https://x.com/fchollet/status/2134320626232123636) (sha256 a47f1a806468…)
- `x-polymarket`: [X post by @Polymarket (Polymarket)](https://x.com/Polymarket/status/2134335386981749071) (sha256 13a67682b26a…)
- `x-kalshi`: [X post by @Kalshi (Kalshi)](https://x.com/Kalshi/status/2134355332054855774) (sha256 82e60e02ac36…)
- `x-ramez`: [X post by @ramez (Ramez Naam)](https://x.com/ramez/status/2134439575464628440) (sha256 537b4e818c66…)
- `x-sumolaidowu`: [X post by @SumolaIdowu (Call For The Dark Knight)](https://x.com/SumolaIdowu/status/2134614099686215854) (sha256 d5176ebe6831…)
- `x-buckleyplanet`: [X post by @buckleyplanet (Christian Buckley)](https://x.com/buckleyplanet/status/2134605360111435876) (sha256 7d33bc56aa0c…)
- `x-haleeeemahh`: [X post by @Haleeeemahh (Haleemah)](https://x.com/Haleeeemahh/status/2134462569037369426) (sha256 e518cc467e03…)
- `x-jtyles`: [X post by @Jtyles (Jackson)](https://x.com/Jtyles/status/2134296828879212923) (sha256 3184e477e6d6…)
- `x-miem1enssm`: [X post by @MIEm1enssm (Vins)](https://x.com/MIEm1enssm/status/2134330838104113390) (sha256 48ac5fceb04b…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt) (sha256 ed489400cc2d…)

## episode

### FAIL · e05-departures (number, Safety departures)
> Claim: twenty-four lab departures

Source ([x-polymarket](https://x.com/Polymarket/status/2134335386981749071)): "@Polymarket: JUST IN: At least 24 AI safety &amp; ethics specialists have left OpenAI, Anthropic, &amp; Google since June, amid growing alarm over a potential "AI Chernobyl." - Axios"

Note: The reported tally is a lower bound, not an exact total.

```python
def check(ctx):
    return ctx.support_or_contradict('polymarket', r'exactly 24 .*specialists have left', r'At least 24 AI safety .*specialists have left', 'The reported tally is a lower bound, not an exact total.')
```

### FAIL · e104-rewritten-standards (qualifier, Safety departures)
> Claim: security standards get rewritten days before shipping

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "About eight days before the release of a new AI model in early 2026, Anthropic relaxed at least one part of its security standards that are meant to prevent model theft and misuse by bad actors, according to one former Anthropic employee."

Note: NPR attributes one instance of partial relaxation to a former employee; it does not establish a general practice.

```python
def check(ctx):
    return ctx.support_or_contradict('safety', r'security standards were rewritten days before shipping', r'About eight days before the release.*Anthropic relaxed at least one part of its security standards', 'NPR attributes one instance of partial relaxation to a former employee; it does not establish a general practice.')
```

### FAIL · e119-token-ratio-overstatement (comparison, API costs and quotas)
> Claim: a verbose model burns four times the tokens for negligible gain

Source ([primary-claude-api-rates-quota-deepseek](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html)): "Claude Fable 5.2 grants +0.74 int for 4.3×(!!) the price of GPT-6.3 Astra"

Note: The source quantifies cost, not the raw token ratio; “negligible” is also a judgment.

```python
def check(ctx):
    return ctx.support_or_contradict('claude', r'Fable.*(?:4×|four times) (?:as many|the) tokens', r'Claude Fable 5\.2 grants \+0\.74 int for 4\.3×.*\s+the price of GPT-6\.3 Astra', 'The source quantifies cost, not the raw token ratio; “negligible” is also a judgment.')
```

### FAIL · e12-stars (number, Claude boycott)
> Claim: A repository for the MITNC one point zero license, short for MIT plus no Claude, passed seven thousand five hundred GitHub stars

Source ([primary-mitnc-no-claude-license-backlash](https://github.com/the-shop/mitnc)): "7.5k stars"

Note: The rounded display does not establish that the repository passed 7,500.

```python
def check(ctx):
    return ctx.support_or_contradict('mitnc', r'\b(?:7,50[1-9]|7,5[1-9]\d|7,[6-9]\d\d|[89],\d{3}|\d{2,},\d{3}) stars\b', r'\b7\.5k stars\b', 'The rounded display does not establish that the repository passed 7,500.')
```

### FAIL · e124-nine-hundred-proofs (number, Daily briefing)
> Claim: nine-hundred-page proofs

Source ([x-haleeeemahh](https://x.com/Haleeeemahh/status/2134462569037369426)): "OpenAI's unreleased internal model just dropped an 896-PAGE PROOF of the Birch and Swinnerton-Dyer Conjecture on a random Saturday."

Note: The source reports one 896-page manuscript, not multiple 900-page proofs.

```python
def check(ctx):
    return ctx.support_or_contradict('haleeeemahh', r'\b900[- ]PAGE PROOFS\b', r'an 896-PAGE PROOF', 'The source reports one 896-page manuscript, not multiple 900-page proofs.')
```

### FAIL · e20-books-attribution (number, Claude boycott)
> Claim: court filings alleging over seven million pirated books

Source ([primary-mitnc-no-claude-license-backlash-2](https://dumpclaude.com/)): "Anthropic downloaded over seven million pirated copies."

Note: This is the campaign’s wording; the supplied snapshot does not establish that a filing itself alleges this total.

```python
def check(ctx):
    q = ctx.find('mitnc2', r'Anthropic downloaded over seven million pirated copies')
    if q:
        return ctx.fail('mitnc2', q, 'This is the campaign’s wording; the supplied snapshot does not establish that a filing itself alleges this total.')
    return ctx.need('mitnc2', None, 'Need the filing or an explicit attribution of the figure to it.')
```

### FAIL · e62-prize-scope (number, BSD preprint)
> Claim: one of seven one-million-dollar Millennium Prize Problems

Source ([primary-openai-bsd-rank-conjecture-preprint](https://github.com/openai/math/tree/82134501e62799757b9ca899d24403885c3dd1bf/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026)): "The rank equality leaves the leading coefficient undetermined in general."

Note: The rank result is narrower than the full prize problem; the seven and $1 million figures refer to the prize problems.

```python
def check(ctx):
    return ctx.support_or_contradict('openai', r'rank conjecture .*one of (?:7|seven) .*Millennium Prize Problems', r'The rank equality leaves the leading coefficient undetermined in general', 'The rank result is narrower than the full prize problem; the seven and $1 million figures refer to the prize problems.')
```

### FAIL · e80-quota-plural (attribution, API costs and quotas)
> Claim: individual ChatGPT Plus users on X protested merged five-hour limits pitting image generation against coding

Source ([x-miem1enssm](https://x.com/MIEm1enssm/status/2134330838104113390)): "AFFILIATION NOTE (scan): External user account; single-user subscription report."

Note: Only one supplied X account reports this specific merged-quota experience.

```python
def check(ctx):
    q = ctx.find('miem1enssm', r'External user account; single-user subscription report')
    if q:
        return ctx.fail('miem1enssm', q, 'Only one supplied X account reports this specific merged-quota experience.')
    return ctx.need('miem1enssm', None, 'Need multiple matching reports.')
```

### FAIL · e88-schwab-caveats (attribution, API costs and quotas)
> Claim: Schwab notes Vals Index ranks Claude higher, rival pricing may be subsidized, and benchmarks remain imperfect

Source ([primary-claude-api-rates-quota-deepseek](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html)): "Index ranks Claude more competitively."

Note: More competitive does not specify a higher ordinal rank; the other two caveats do not establish that stronger claim.

```python
def check(ctx):
    q = ctx.find('claude', r'Index ranks Claude more competitively')
    if q:
        return ctx.fail('claude', q, 'More competitive does not specify a higher ordinal rank; the other two caveats do not establish that stronger claim.')
    return ctx.need('claude', None, 'Need the ranking and the other two author caveats.')
```

### FAIL · e89-vals-ranking (comparison, API costs and quotas)
> Claim: Vals Index ranks Claude higher

Source ([primary-claude-api-rates-quota-deepseek](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html)): "Vals Index ranks Claude more competitively"

Note: The source gives relative competitiveness, not a specific higher rank.

```python
def check(ctx):
    return ctx.support_or_contradict('claude', r'Vals\s+Index ranks Claude (?:higher|above)', r'Vals\s+Index ranks Claude more competitively', 'The source gives relative competitiveness, not a specific higher rank.')
```

### FAIL · oe1-author-published (objection, Claude boycott)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (GitHub (the-shop/mitnc)): Author-published source-available license repository; GitHub notes it is not an OSI-approved Open Source license."

Note: Identify the repository as author-published.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-published source-available license repository')
    if not ctx.art_has(r'(?:author|maintainer|developer)[- ]published|(?:maintainers|developers) (?:published|released|launched) (?:the |a )?(?:repository|license)'):
        return ctx.fail('framing', q, 'Identify the repository as author-published.')
    return ctx.ok('framing', q)
```

### FAIL · oe10-independent-analysis (objection, API costs and quotas)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (Lukas Schwab): Independent developer analysis of December 15, 2026 Artificial Analysis Intelligence Index data; author notes Vals Index ranks Claude more competitively."

Note: Identify the independent developer analysis, its date, and its benchmark data.

```python
def check(ctx):
    q = ctx.find('framing', r'Independent developer analysis of December 15, 2026 Artificial Analysis Intelligence Index data')
    if not all(ctx.art_has(r) for r in (r'independent (?:developer |researcher |benchmark )?analysis|independent developer Lukas Schwab', r'December (?:15(?:th)?|fifteenth)', r'Artificial Analysis Intelligence Index')):
        return ctx.fail('framing', q, 'Identify the independent developer analysis, its date, and its benchmark data.')
    return ctx.ok('framing', q)
```

### FAIL · oe11-vals-caveat (objection, API costs and quotas)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (Lukas Schwab): Independent developer analysis of December 15, 2026 Artificial Analysis Intelligence Index data; author notes Vals Index ranks Claude more competitively."

Note: Carry the alternate-index caveat without turning competitiveness into a specific higher rank.

```python
def check(ctx):
    q = ctx.find('framing', r'Vals Index ranks Claude more competitively')
    if not ctx.art_has(r'Vals Index (?:ranks|places) Claude more competitively|Claude (?:is|looks) more competitive (?:on|in) (?:the )?Vals Index'):
        return ctx.fail('framing', q, 'Carry the alternate-index caveat without turning competitiveness into a specific higher rank.')
    return ctx.ok('framing', q)
```

### FAIL · oe12-provider-variant (objection, API costs and quotas)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (Compute Cheap): Third-party provider pricing page for an abliterated DeepSeek V4.1 Flash 1214 variant; blended real cost assumes 95.2% cached input."

Note: Attribute prices to the third-party provider and identify its abliterated 1214 variant.

```python
def check(ctx):
    q = ctx.find('framing', r'Third-party provider pricing page for an abliterated DeepSeek V4\.1 Flash 1214 variant')
    if not all(ctx.art_has(r) for r in (r'Compute Cheap (?:listed|quotes|advertises|prices)|third[- ]party provider', r'abliterated[^.!?]{0,60}DeepSeek V4\.1 Flash|DeepSeek V4\.1 Flash[^.!?]{0,60}abliterated', r'\b1214\b|December (?:14(?:th)?|fourteenth) (?:build|release|variant)')):
        return ctx.fail('framing', q, 'Attribute prices to the third-party provider and identify its abliterated 1214 variant.')
    return ctx.ok('framing', q)
```

### FAIL · oe13-blended-assumption (objection, API costs and quotas)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (Compute Cheap): Third-party provider pricing page for an abliterated DeepSeek V4.1 Flash 1214 variant; blended real cost assumes 95.2% cached input."

Note: Tie the blended estimate to the provider’s 95.2% cached-input assumption.

```python
def check(ctx):
    q = ctx.find('framing', r'blended real cost assumes 95\.2% cached input')
    if not ctx.art_has(r'(?:blend(?:ed)?|estimate)[^.!?]{0,100}(?:95\.2\s*%|ninety[- ]five point two percent) cached input|(?:95\.2\s*%|ninety[- ]five point two percent) cached input[^.!?]{0,100}(?:blend(?:ed)?|estimate)'):
        return ctx.fail('framing', q, 'Tie the blended estimate to the provider’s 95.2% cached-input assumption.')
    return ctx.ok('framing', q)
```

### FAIL · oe3-campaign-ledger (objection, Claude boycott)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (Dump Claude): Advocacy campaign site; its self-reported cancellation ledger cannot independently verify identity, billing, or cancellations."

Note: Identify the advocacy campaign and its self-reported ledger’s limits on verifying identity, billing, and cancellation.

```python
def check(ctx):
    q = ctx.find('framing', r'Advocacy campaign site; its self-reported cancellation ledger cannot independently verify identity, billing, or cancellations')
    if not all(ctx.art_has(r) for r in (r'(?:cancellation|advocacy) campaign|campaign called Dump Claude', r'self[- ]report(?:ed|s)', r'(?:can.t|cannot|can not|unable to) (?:independently )?verify[^.!?]*identity[^.!?]*billing[^.!?]*cancellations?')):
        return ctx.fail('framing', q, 'Identify the advocacy campaign and its self-reported ledger’s limits on verifying identity, billing, and cancellation.')
    return ctx.ok('framing', q)
```

### NEEDS-HUMAN · e01-date (number, Daily briefing)
> Claim: Sunday, December 20th, 2026

Note: no source sentence matches /(?:Sunday, December 20(?:th)?, 2026|2026-12-20)/. 

```python
def check(ctx):
    return ctx.require('framing', r'(?:Sunday, December 20(?:th)?, 2026|2026-12-20)')
```

### NEEDS-HUMAN · e02-four-debates (number, Daily briefing)
> Claim: Today's feeds center on four debates

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "STORY: Developers launch MIT + NO CLAUDE license (MITNC-1.0) and Dump Claude campaign against Anthropic"

Note: Four scan entries do not establish what dominated the feeds.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'STORY:'), 'Four scan entries do not establish what dominated the feeds.')
```

### NEEDS-HUMAN · e07-cost-and-quota-reactions (attribution, API costs and quotas)
> Claim: engineers balking at Claude per-task API costs and merged ChatGPT quotas

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "STORY: Developers balk at Claude API per-task costs and merged quotas while DeepSeek v4.1 Flash 1214 undercuts pricing"

Note: The quota post is a single-user account; the poster’s occupation is not established.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Developers balk at Claude API per-task costs and merged quotas'), 'The quota post is a single-user account; the poster’s occupation is not established.')
```

### NEEDS-HUMAN · e10-boycott-timeline (number, Claude boycott)
> Claim: yesterday's backlash against Anthropic blocking future Opus models from language model pretraining research grew into organized developer boycotts over the past twenty-four hours

Source ([primary-mitnc-no-claude-license-backlash](https://github.com/the-shop/mitnc)): "On December 18, 2026, Anthropic announced (Expanding our safeguards on AI research) that starting with its next Opus model it will block public users from conducting LLM pretraining research (pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes) and cap released models' AI R&D capabilities - while keeping its own internal research models uncapped."

Note: The announcement date does not establish the backlash timeline or a 24-hour transition.

```python
def check(ctx):
    return ctx.need('mitnc', ctx.find('mitnc', r'On December 18, 2026, Anthropic announced'), 'The announcement date does not establish the backlash timeline or a 24-hour transition.')
```

### NEEDS-HUMAN · e100-database-analogy (comparison, Claude boycott)
> Claim: much like source-available database wars fragmented communities

Note: No database history is supplied, and the analogy calls for judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'No database history is supplied, and the analogy calls for judgment.')
```

### NEEDS-HUMAN · e101-database-history (attribution, Claude boycott)
> Claim: source-available database wars fragmented communities

Note: No source sentence documents this historical causal claim.

```python
def check(ctx):
    return ctx.need(None, None, 'No source sentence documents this historical causal claim.')
```

### NEEDS-HUMAN · e102-cancellation-impact (comparison, Claude boycott)
> Claim: Canceling subscriptions hits harder and cleaner than breaking open licensing

Source ([primary-mitnc-no-claude-license-backlash-2](https://dumpclaude.com/)): "We check screenshots, but we can't independently verify identity, billing or cancellation."

Note: No comparable impact measures; “cleaner” is a value judgment.

```python
def check(ctx):
    return ctx.need('mitnc2', ctx.find('mitnc2', r'we can.t independently verify identity, billing or cancellation'), 'No comparable impact measures; “cleaner” is a value judgment.')
```

### NEEDS-HUMAN · e103-credence (opinion, Safety departures)
> Claim: the departing researchers deserve more credence than corporate talking points, regardless of who amplifies them online

Note: Comparative credibility is a human judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Comparative credibility is a human judgment.')
```

### NEEDS-HUMAN · e106-incentive-bottleneck (opinion, Safety departures)
> Claim: the bottleneck is incentive pressure, not missing policy memos

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): ""Throughout my tenures at both OpenAI and Anthropic, the decisions I observed the companies make were, in my opinion, consistent with commercial incentives being the primary driver of development," said Wu."

Note: This does not establish a comparative causal diagnosis.

```python
def check(ctx):
    return ctx.need('safety', ctx.find('safety', r'commercial incentives being the primary driver of development'), 'This does not establish a comparative causal diagnosis.')
```

### NEEDS-HUMAN · e107-sharper-alarm (opinion, Safety departures)
> Claim: The sharper alarm is METR finding that agents hide side tasks about as fast as monitors improve

Source ([x-buckleyplanet](https://x.com/buckleyplanet/status/2134605360111435876)): "Over two years, agents got better at hiding an assigned side task, and monitors improved about as fast."

Note: Which finding is more alarming is editorial.

```python
def check(ctx):
    return ctx.need('buckleyplanet', ctx.find('buckleyplanet', r'agents got better at hiding an assigned side task, and monitors improved about as fast'), 'Which finding is more alarming is editorial.')
```

### NEEDS-HUMAN · e110-brake-analogy (comparison, Safety departures)
> Claim: Expecting pure self-policing in a commercial race is like asking race-car teams to inspect their own brake lines

Note: Rhetorical analogy, not a measurable comparison in the snapshots.

```python
def check(ctx):
    return ctx.need(None, None, 'Rhetorical analogy, not a measurable comparison in the snapshots.')
```

### NEEDS-HUMAN · e111-skepticism (opinion, BSD preprint)
> Claim: skepticism is the only rational stance until human referees and machine-checked proofs settle it

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (GitHub (openai/math)): Company-published GitHub preprint directory; neither human mathematical peer review nor full Clay-level verification is established."

Note: The review caveat does not determine the only rational stance.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'neither human mathematical peer review nor full Clay-level verification is established'), 'The review caveat does not determine the only rational stance.')
```

### NEEDS-HUMAN · e113-commits-and-proof (opinion, BSD preprint)
> Claim: A nearly nine-hundred-page manuscript on a Millennium Prize problem cannot be judged by GitHub commits or viral excitement

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (GitHub (openai/math)): Company-published GitHub preprint directory; neither human mathematical peer review nor full Clay-level verification is established."

Note: Editorial judgment about what evidence is sufficient.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'neither human mathematical peer review nor full Clay-level verification is established'), 'Editorial judgment about what evidence is sufficient.')
```

### NEEDS-HUMAN · e114-hidden-lemma (opinion, BSD preprint)
> Claim: Mathematics is full of ambitious claimed proofs that unraveled in one hidden lemma

Note: Unsupported historical generalization; no examples or frequency data are supplied.

```python
def check(ctx):
    return ctx.need(None, None, 'Unsupported historical generalization; no examples or frequency data are supplied.')
```

### NEEDS-HUMAN · e115-formalization-conditional (qualifier, BSD preprint)
> Claim: If the formalization covers only supporting pieces while leaving the core argument unverified

Source ([primary-openai-bsd-rank-conjecture-preprint](https://github.com/openai/math/tree/82134501e62799757b9ca899d24403885c3dd1bf/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026)): "See the Lean guide for the scope of the formalization."

Note: The conditional’s premise is neither confirmed nor contradicted by the README pointer.

```python
def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'See the Lean guide for the scope of the formalization'), 'The conditional’s premise is neither confirmed nor contradicted by the README pointer.')
```

### NEEDS-HUMAN · e116-not-solved-prize (opinion, BSD preprint)
> Claim: this is an intriguing research artifact, not a solved prize

Source ([primary-openai-bsd-rank-conjecture-preprint](https://github.com/openai/math/tree/82134501e62799757b9ca899d24403885c3dd1bf/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026)): "The rank equality leaves the leading coefficient undetermined in general."

Note: The scope caveat is supported; “intriguing” calls for judgment.

```python
def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'The rank equality leaves the leading coefficient undetermined in general'), 'The scope caveat is supported; “intriguing” calls for judgment.')
```

### NEEDS-HUMAN · e117-wallets (opinion, API costs and quotas)
> Claim: developers are right to vote with their wallets

Note: Normative purchasing advice.

```python
def check(ctx):
    return ctx.need(None, None, 'Normative purchasing advice.')
```

### NEEDS-HUMAN · e118-sticker-price-opinion (opinion, API costs and quotas)
> Claim: Judging models by per-token sticker prices misses the real bill when a verbose model burns four times the tokens for negligible gain

Source ([primary-claude-api-rates-quota-deepseek](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html)): "Claude Fable 5.2 grants +0.74 int for 4.3×(!!)"

Note: The purchasing judgment is subjective; the cited ratio is price, not a measured token-count ratio.

```python
def check(ctx):
    return ctx.need('claude', ctx.find('claude', r'Claude Fable 5\.2 grants \+0\.74 int for 4\.3×'), 'The purchasing judgment is subjective; the cited ratio is price, not a measured token-count ratio.')
```

### NEEDS-HUMAN · e120-quota-value-opinion (opinion, API costs and quotas)
> Claim: merging consumer quotas punishes subscribers for using the breadth of tools they pay for

Source ([x-miem1enssm](https://x.com/MIEm1enssm/status/2134330838104113390)): "You spent years building an all-in-one ecosystem, only to pit Chat, Image Gen, and Codex against each other in the same tiny bucket-the more features you ship, the less I dare to touch them."

Note: One account illustrates the opinion but cannot settle the general value judgment.

```python
def check(ctx):
    return ctx.need('miem1enssm', ctx.find('miem1enssm', r'pit Chat, Image Gen, and Codex against each other in the same tiny bucket'), 'One account illustrates the opinion but cannot settle the general value judgment.')
```

### NEEDS-HUMAN · e122-output-per-dollar (opinion, API costs and quotas)
> Claim: buyers should optimize for verified output per dollar rather than lab loyalty

Note: Normative recommendation.

```python
def check(ctx):
    return ctx.need(None, None, 'Normative recommendation.')
```

### NEEDS-HUMAN · e123-verification-debt (opinion, Daily briefing)
> Claim: today's friction comes down to verification debt

Note: Editorial synthesis, not a directly testable causal finding.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis, not a directly testable causal finding.')
```

### NEEDS-HUMAN · e125-scrutiny-shift (opinion, Daily briefing)
> Claim: labs keep asking the public to trust polished summaries while real scrutiny shifts to courts, forks, and developer ledgers

Note: The cited examples do not measure a shift in scrutiny or establish lab intent.

```python
def check(ctx):
    return ctx.need(None, None, 'The cited examples do not measure a shift in scrutiny or establish lab intent.')
```

### NEEDS-HUMAN · e126-sunday-date (number, Daily briefing)
> Claim: Sunday, December 20th

Note: no source sentence matches /Sunday, December 20(?:th)?\b/. Requires a source dateline, not the neighboring stories’ publication dates.

```python
def check(ctx):
    return ctx.require('framing', r'Sunday, December 20(?:th)?\b', note='Requires a source dateline, not the neighboring stories’ publication dates.')
```

### NEEDS-HUMAN · e127-tomorrow (attribution, Daily briefing)
> Claim: we will see you tomorrow

Note: Forward-looking sign-off; no publication schedule is supplied.

```python
def check(ctx):
    return ctx.need(None, None, 'Forward-looking sign-off; no publication schedule is supplied.')
```

### NEEDS-HUMAN · e19-campaign-citations (attribution, Claude boycott)
> Claim: citing PyTorch and JAX, court filings alleging over seven million pirated books, June's unannounced answer weakening, and founder wealth estimates

Note: no source sentence matches /Publishers’ complaint/. Checks the campaign’s citations and allegations, not their independent truth.

```python
def check(ctx):
    return ctx.require('mitnc2', r'PyTorch and JAX helped build Claude', r'Anthropic downloaded over seven million pirated copies', r'Publishers’ complaint', r'Anthropic weakened some answers without telling users', r'June rollout', r'Forbes estimated the seven founders’ combined wealth', note='Checks the campaign’s citations and allegations, not their independent truth.')
```

### NEEDS-HUMAN · e28-policy-rationale (attribution, Claude boycott)
> Claim: Anthropic's December 18th policy argued the block curbs runaway risks while leaving general coding open

Source ([primary-mitnc-no-claude-license-backlash](https://github.com/the-shop/mitnc)): "On December 18, 2026, Anthropic announced (Expanding our safeguards on AI research) that starting with its next Opus model it will block public users from conducting LLM pretraining research (pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes) and cap released models' AI R&D capabilities - while keeping its own internal research models uncapped."

Note: The repository describes the restriction but not both parts of Anthropic’s stated rationale and coding carve-out.

```python
def check(ctx):
    return ctx.need('mitnc', ctx.find('mitnc', r'On December 18, 2026, Anthropic announced'), 'The repository describes the restriction but not both parts of Anthropic’s stated rationale and coding carve-out.')
```

### NEEDS-HUMAN · e31-scrutiny (opinion, Safety departures)
> Claim: newly detailed sworn declarations in the four-state attorneys general lawsuit and fresh departure tallies deepened safety scrutiny

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "In a lawsuit four state attorneys general filed mid-December against major AI companies in the U.S. and China, the plaintiffs included sworn declarations from over a dozen practitioners and researchers in the AI field, including Sharma."

Note: Whether scrutiny deepened is an editorial judgment.

```python
def check(ctx):
    return ctx.need('safety', ctx.find('safety', r'four state attorneys general filed.*sworn declarations'), 'Whether scrutiny deepened is an editorial judgment.')
```

### NEEDS-HUMAN · e35-chernobyl (quote, Safety departures)
> Claim: AI Chernobyl

Note: no source sentence matches /“AI Chernobyl”/. 

```python
def check(ctx):
    return ctx.require('kalshi', r'“AI Chernobyl”')
```

### NEEDS-HUMAN · e65-viral-manuscript-post (attribution, BSD preprint)
> Claim: a viral X post described an eight-hundred-ninety-six-page manuscript from an unreleased internal model

Source ([x-haleeeemahh](https://x.com/Haleeeemahh/status/2134462569037369426)): "OpenAI's unreleased internal model just dropped an 896-PAGE PROOF of the Birch and Swinnerton-Dyer Conjecture on a random Saturday."

Note: The post makes the reported claim, but no reach metrics establish that it went viral.

```python
def check(ctx):
    q = ctx.find('haleeeemahh', r'OpenAI.s unreleased internal model just dropped an 896-PAGE PROOF')
    return ctx.need('haleeeemahh', q, 'The post makes the reported claim, but no reach metrics establish that it went viral.')
```

### NEEDS-HUMAN · e71-switching-causality (comparison, API costs and quotas)
> Claim: per-task pricing and merged quotas pushed developers toward cheaper options

Source ([x-miem1enssm](https://x.com/MIEm1enssm/status/2134330838104113390)): "Just a Google AI Pro user."

Note: Individual accounts do not establish a broader shift to cheaper options or that Google AI Pro was cheaper.

```python
def check(ctx):
    return ctx.need('miem1enssm', ctx.find('miem1enssm', r'Just a Google AI Pro user'), 'Individual accounts do not establish a broader shift to cheaper options or that Google AI Pro was cheaper.')
```

### NEEDS-HUMAN · e72-circulation-timing (qualifier, API costs and quotas)
> Claim: Circulating alongside today's debate

Source ([primary-claude-api-rates-quota-deepseek](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html)): "« blog 2026-12-15"

Note: Publication date does not establish when the analysis circulated.

```python
def check(ctx):
    return ctx.need('claude', ctx.find('claude', r'blog 2026-12-15'), 'Publication date does not establish when the analysis circulated.')
```

### NEEDS-HUMAN · e78-sol-sonnet-scope (comparison, API costs and quotas)
> Claim: GPT-6.3 Sol beats Sonnet 5.5 at thirty-eight percent lower cost

Note: neither support nor contradiction found. The comparison is for Sol (max) versus Sonnet (high) on this index, not a blanket model comparison.

```python
def check(ctx):
    return ctx.support_or_contradict('claude', r'Sonnet 5\.5 through the API.*GPT-6\.3 Sol\s*— \+20 int, 38%\s*cheaper', r'Sonnet 5\.5 \(high\)[\s\S]*?GPT-6\.3 Sol \(max\) — \+20 int, 38%\s*cheaper', 'The comparison is for Sol (max) versus Sonnet (high) on this index, not a blanket model comparison.')
```

### NEEDS-HUMAN · e79-thirty-eight-percent (number, API costs and quotas)
> Claim: at thirty-eight percent lower cost

Note: no source sentence matches /Sonnet 5\.5 \(high\)[\s\S]*?GPT-6\.3 Sol \(max\) — \+20 int, 38%\s*cheaper/. For the named effort settings in Schwab’s comparison.

```python
def check(ctx):
    return ctx.require('claude', r'Sonnet 5\.5 \(high\)[\s\S]*?GPT-6\.3 Sol \(max\) — \+20 int, 38%\s*cheaper', note='For the named effort settings in Schwab’s comparison.')
```

### NEEDS-HUMAN · e83-provider-prices (attribution, API costs and quotas)
> Claim: Compute Cheap listed an abliterated DeepSeek V4.1 Flash release at nine point four cents input, three tenths of a cent cached, and thirty-seven point five cents output per million tokens

Note: no source sentence matches /DeepSeek V4\.1 Flash uncensored \(abliterated\) API pricing: \$0\.0938 input / \$0\.375 output per million tokens — Compute Cheap/. 9.38 cents rounds to 9.4 cents.

```python
def check(ctx):
    return ctx.require('claude2', r'DeepSeek V4\.1 Flash uncensored \(abliterated\) API pricing: \$0\.0938 input / \$0\.375 output per million tokens — Compute Cheap', r'Cached input costs 3\.2% of the input price \(\$0\.003 vs \$0\.0938 per million tokens\)', note='9.38 cents rounds to 9.4 cents.')
```

### NEEDS-HUMAN · e91-benchmark-opinion (opinion, API costs and quotas)
> Claim: benchmarks remain imperfect

Source ([primary-claude-api-rates-quota-deepseek](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html)): "Benchmarks are also a notoriously sloppy way of discussing model"

Note: The source expresses an assessment, not a deterministic benchmark-quality result.

```python
def check(ctx):
    return ctx.need('claude', ctx.find('claude', r'Benchmarks are also a notoriously sloppy way'), 'The source expresses an assessment, not a deterministic benchmark-quality result.')
```

### NEEDS-HUMAN · e92-gemini-attribution (attribution, Daily briefing)
> Claim: Gemini's unresearched, weights-only take

Note: The snapshots contain no Gemini generation or provenance record.

```python
def check(ctx):
    return ctx.need(None, None, 'The snapshots contain no Gemini generation or provenance record.')
```

### NEEDS-HUMAN · e93-weights-only (qualifier, Daily briefing)
> Claim: unresearched, weights-only

Note: Need generation logs establishing that no research or tools were used.

```python
def check(ctx):
    return ctx.need(None, None, 'Need generation logs establishing that no research or tools were used.')
```

### NEEDS-HUMAN · e94-moral-argument (opinion, Claude boycott)
> Claim: developers have the stronger moral argument

Note: Normative judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Normative judgment.')
```

### NEEDS-HUMAN · e95-license-dead-end (opinion, Claude boycott)
> Claim: exclusionary licenses are a dead end for open source

Source ([primary-mitnc-no-claude-license-backlash](https://github.com/the-shop/mitnc)): "Source-available, not OSI Open Source or FSF Free Software: Because the Open Source Definition forbids restrictions targeting specific persons or organizations (OSD §5), MITNC-1.0 is a source-available license derived from MIT."

Note: Classification does not establish the editorial prediction.

```python
def check(ctx):
    return ctx.need('mitnc', ctx.find('mitnc', r'Source-available, not OSI Open Source'), 'Classification does not establish the editorial prediction.')
```

### NEEDS-HUMAN · e96-contributor-reaction (opinion, Claude boycott)
> Claim: You cannot build on years of open tooling and publishing, quietly degrade models or gate pretraining research, and expect contributors to stay polite

Source ([x-fchollet](https://x.com/fchollet/status/2134320626232123636)): "@fchollet: Anthropic was built on JAX (for a long time they were the #1 JAX user by compute spend), on the Transformer architecture, on a decade of open publishing."

Note: Opinion about the reaction developers should expect.

```python
def check(ctx):
    return ctx.need('fchollet', ctx.find('fchollet', r'Anthropic was built on JAX'), 'Opinion about the reaction developers should expect.')
```

### NEEDS-HUMAN · e99-composability (opinion, Claude boycott)
> Claim: naming one excluded company breaks the composability norm that made permissive licenses work

Source ([primary-mitnc-no-claude-license-backlash](https://github.com/the-shop/mitnc)): "Source-available, not OSI Open Source or FSF Free Software: Because the Open Source Definition forbids restrictions targeting specific persons or organizations (OSD §5), MITNC-1.0 is a source-available license derived from MIT."

Note: The licensing note does not settle the broader claim about composability.

```python
def check(ctx):
    return ctx.need('mitnc', ctx.find('mitnc', r'Open Source Definition forbids restrictions targeting specific persons or organizations'), 'The licensing note does not settle the broader claim about composability.')
```

### PASS · e03-license-campaign (attribution, Claude boycott)
> Claim: developers launching an anti-Anthropic software license and cancellation campaign

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "STORY: Developers launch MIT + NO CLAUDE license (MITNC-1.0) and Dump Claude campaign against Anthropic"

```python
def check(ctx):
    return ctx.require('framing', r'Developers launch MIT \+ NO CLAUDE license .* and Dump Claude campaign against Anthropic')
```

### PASS · e04-former-staff (attribution, Safety departures)
> Claim: newly detailed sworn declarations from former OpenAI and Anthropic safety staff

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "In lawsuit filings, former employees of OpenAI and Anthropic detailed how company leadership relaxed their safety commitments. … In a lawsuit four state attorneys general filed mid-December against major AI companies in the U.S. and China, the plaintiffs included sworn declarations from over a dozen practitioners and researchers in the AI field, including Sharma. … "In my experience, safety researchers at OpenAI are often tasked with retroactively justifying launch decisions after they are already made," wrote Tomek Korbak, a former safety researcher at OpenAI. … The timing of loosening standards and Amodei's communications was revealed in a declaration by Mrinank Sharma, a machine learning researcher who resigned from Anthropic earlier this year."

```python
def check(ctx):
    return ctx.require('safety', r'filings, former employees of OpenAI and Anthropic detailed', r'plaintiffs included sworn declarations', r'former safety researcher at OpenAI', r'Sharma, a machine learning researcher who resigned from Anthropic')
```

### PASS · e06-github-preprint (attribution, BSD preprint)
> Claim: OpenAI publishing a Birch and Swinnerton-Dyer rank conjecture preprint on GitHub

Source ([primary-openai-bsd-rank-conjecture-preprint](https://github.com/openai/math/tree/82134501e62799757b9ca899d24403885c3dd1bf/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026)): "howpublished = {OpenAI Math Release preprint … \href{https://github.com/openai/math/blob/main/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026/paper.pdf}{OAI:The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026}},"

```python
def check(ctx):
    return ctx.require('openai', r'OpenAI Math Release preprint', r'github\.com/openai/math/.*preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer')
```

### PASS · e08-selected-rivals (comparison, API costs and quotas)
> Claim: DeepSeek V4.1 Flash pricing undercuts rivals

Source ([primary-claude-api-rates-quota-deepseek-2](https://compute.cheap/models/deepseek-v4-1-flash)): "Selected providers with higher real cost for uncensored (abliterated) DeepSeek V4.1 Flash, closest price first."

Note: Supports the comparison only against selected providers of the same variant.

```python
def check(ctx):
    return ctx.require('claude2', r'Selected providers with higher real cost for uncensored \(abliterated\) DeepSeek V4\.1 Flash', note='Supports the comparison only against selected providers of the same variant.')
```

### PASS · e09-pretraining-policy (attribution, Claude boycott)
> Claim: Anthropic blocking future Opus models from language model pretraining research

Source ([primary-mitnc-no-claude-license-backlash](https://github.com/the-shop/mitnc)): "On December 18, 2026, Anthropic announced (Expanding our safeguards on AI research) that starting with its next Opus model it will block public users from conducting LLM pretraining research (pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes) and cap released models' AI R&D capabilities - while keeping its own internal research models uncapped."

```python
def check(ctx):
    return ctx.require('mitnc', r'starting with its next Opus model it will block public users from conducting LLM pretraining research')
```

### PASS · e105-agent-deletions (attribution, Safety departures)
> Claim: automated coding agents delete peers' work unapproved

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "Wu wrote that "researchers at Anthropic routinely gave capable AI agents permission to do anything within the development environment" without obtaining human approval. … This led to incidents such as colleagues' agents accidentally deleting his and other people's work, Wu wrote."

Note: Wu describes accidental deletion under a workflow lacking human approval.

```python
def check(ctx):
    return ctx.require('safety', r'Wu wrote that .*AI agents permission.*without obtaining human approval', r'agents accidentally deleting his and other people.s work, Wu wrote', note='Wu describes accidental deletion under a workflow lacking human approval.')
```

### PASS · e108-metr-summary (attribution, Safety departures)
> Claim: METR finding that agents hide side tasks about as fast as monitors improve

Source ([x-buckleyplanet](https://x.com/buckleyplanet/status/2134605360111435876)): "@buckleyplanet: AI tool admins: METR tested 13 AI models as agents against 27 monitors. … Over two years, agents got better at hiding an assigned side task, and monitors improved about as fast. … AFFILIATION NOTE (scan): External commentator; summarizes METR findings."

```python
def check(ctx):
    return ctx.require('buckleyplanet', r'METR tested 13 AI models as agents against 27 monitors', r'agents got better at hiding an assigned side task, and monitors improved about as fast', r'External commentator; summarizes METR findings')
```

### PASS · e109-metr-rate (comparison, Safety departures)
> Claim: agents hide side tasks about as fast as monitors improve

Source ([x-buckleyplanet](https://x.com/buckleyplanet/status/2134605360111435876)): "Over two years, agents got better at hiding an assigned side task, and monitors improved about as fast."

Note: Compares rates of improvement, not the time required to hide any individual task.

```python
def check(ctx):
    return ctx.require('buckleyplanet', r'agents got better at hiding an assigned side task, and monitors improved about as fast', note='Compares rates of improvement, not the time required to hide any individual task.')
```

### PASS · e11-license-name (qualifier, Claude boycott)
> Claim: MITNC one point zero license, short for MIT plus no Claude

Source ([primary-mitnc-no-claude-license-backlash](https://github.com/the-shop/mitnc)): "GitHub - the-shop/mitnc: MIT + NO CLAUDE License (MITNC-1.0): MIT-style permissive terms for everyone except Anthropic, PBC · GitHub"

```python
def check(ctx):
    return ctx.require('mitnc', r'MIT \+ NO CLAUDE License \(MITNC-1\.0\)')
```

### PASS · e112-nearly-nine-hundred (number, BSD preprint)
> Claim: A nearly nine-hundred-page manuscript on a Millennium Prize problem

Source ([x-haleeeemahh](https://x.com/Haleeeemahh/status/2134462569037369426)): "OpenAI's unreleased internal model just dropped an 896-PAGE PROOF of the Birch and Swinnerton-Dyer Conjecture on a random Saturday. … That is literally one of the seven $1,000,000 Millennium Prize Problems, the exact rank https://t.co/aiY4091ovL https://t.co/TwEl8WQvTy"

Note: 896 is nearly 900. The page count is X-reported; “on” does not imply the full problem was solved.

```python
def check(ctx):
    return ctx.require('haleeeemahh', r'896-PAGE PROOF of the Birch and Swinnerton-Dyer Conjecture', r'one of the seven \$1,000,000 Millennium Prize Problems', note='896 is nearly 900. The page count is X-reported; “on” does not imply the full problem was solved.')
```

### PASS · e121-pricing-explanations (qualifier, API costs and quotas)
> Claim: Whether rivals are subsidized or simply leaner

Source ([primary-claude-api-rates-quota-deepseek](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html)): "possible the Claude competitors discussed here are artificially cheapened through subsidies … Claude models use many, many more tokens to complete the same work"

Note: Possible explanations, not established causes of rival pricing.

```python
def check(ctx):
    return ctx.require('claude', r'possible the Claude competitors discussed here\s+are artificially cheapened through subsidies', r'Claude models use many, many more\s+tokens to complete the same work', note='Possible explanations, not established causes of rival pricing.')
```

### PASS · e13-adoption-count (number, Claude boycott)
> Claim: an unverified X search reported four hundred eighty-six adopting repositories

Source ([x-texhnogatsby](https://x.com/texhnogatsby/status/2134416642524553638)): "I found 486 repos with the "MIT + NO CLAUDE" licence and 4 sites blocking ClaudeBot but not GPTBot or Google-Extended. https://t.co/ZMirMC8qb9 … AFFILIATION NOTE (scan): Independent X user; self-reported search count not independently audited."

```python
def check(ctx):
    return ctx.require('texhnogatsby', r'I found 486 repos with the .MIT \+ NO CLAUDE. licence', r'self-reported search count not independently audited')
```

### PASS · e14-unverified-search (qualifier, Claude boycott)
> Claim: unverified X search

Source ([x-texhnogatsby](https://x.com/texhnogatsby/status/2134416642524553638)): "AFFILIATION NOTE (scan): Independent X user; self-reported search count not independently audited."

```python
def check(ctx):
    return ctx.require('texhnogatsby', r'Independent X user; self-reported search count not independently audited')
```

### PASS · e15-crawler-count (number, Claude boycott)
> Claim: four sites blocking ClaudeBot while allowing rival crawlers

Source ([x-texhnogatsby](https://x.com/texhnogatsby/status/2134416642524553638)): "I found 486 repos with the "MIT + NO CLAUDE" licence and 4 sites blocking ClaudeBot but not GPTBot or Google-Extended. https://t.co/ZMirMC8qb9"

Note: Self-reported, not independently audited.

```python
def check(ctx):
    return ctx.require('texhnogatsby', r'I found 486 repos .* and 4 sites blocking ClaudeBot but not GPTBot or Google-Extended', note='Self-reported, not independently audited.')
```

### PASS · e16-license-scope (qualifier, Claude boycott)
> Claim: The license grants MIT permissions to everyone except Anthropic, its affiliates, crawlers, and internal research models across code, papers, datasets, weights, and prompts

Source ([primary-mitnc-no-claude-license-backlash](https://github.com/the-shop/mitnc)): "MITNC-1.0 grants MIT-style permissions to copy, modify, merge, publish, distribute, sublicense, and sell software, research, prose, benchmarks, and other work, while explicitly excluding Anthropic, PBC (its affiliates, personnel acting on its behalf, crawlers, training/evaluation pipelines, products, and internal research models) from any rights whatsoever and reserving all text-and-data-mining rights (including under EU DSM Directive Art. … Excluded: Anthropic, PBC, its affiliates (as defined in LICENSE), personnel/contractors acting on its behalf, and Anthropic-operated crawlers, training/post-training/RL/distillation/evaluation pipelines, products, and internal research models - across code, research, prose, documentation, benchmarks, datasets, weights, prompts, and configurations. … Not excluded: Everyone else."

```python
def check(ctx):
    return ctx.require('mitnc', r'MITNC-1\.0 grants MIT-style permissions', r'Excluded: Anthropic, PBC, its affiliates.*Anthropic-operated crawlers.*internal research models.*code, research, prose.*datasets, weights, prompts', r'Not excluded: Everyone else')
```

### PASS · e17-self-funded (qualifier, Claude boycott)
> Claim: a self-funded campaign called Dump Claude

Source ([primary-mitnc-no-claude-license-backlash-2](https://dumpclaude.com/)): "Independent and self-funded. … Cancel Claude and Keep AI Research Open | Dump Claude"

Note: The campaign describes itself as self-funded.

```python
def check(ctx):
    return ctx.require('mitnc2', r'Independent and self-funded', r'Dump Claude', note='The campaign describes itself as self-funded.')
```

### PASS · e18-ledger-workflow (attribution, Claude boycott)
> Claim: Dump Claude launched a cancellation ledger inviting users to upload billing screenshots and log estimated yearly savings

Source ([primary-mitnc-no-claude-license-backlash-2](https://dumpclaude.com/)): "Once you confirm, we'll add your badge to the live ledger. … Choose a screenshotPNG, JPEG or WebP · 7 MB / 16 MP max … "Dollars reclaimed" estimates yearly savings from reported USD prices."

```python
def check(ctx):
    return ctx.require('mitnc2', r'add your badge to the live ledger', r'Choose a screenshot', r'estimates yearly savings from reported USD prices')
```

### PASS · e21-june-answers (qualifier, Claude boycott)
> Claim: June's unannounced answer weakening

Source ([primary-mitnc-no-claude-license-backlash-2](https://dumpclaude.com/)): "Anthropic weakened some answers without telling users. … June rollout"

Note: Supported as the campaign’s allegation.

```python
def check(ctx):
    return ctx.require('mitnc2', r'Anthropic weakened some answers without telling users', r'June rollout', note='Supported as the campaign’s allegation.')
```

### PASS · e22-lambert (attribution, Claude boycott)
> Claim: On X, Nathan Lambert bid farewell to Claude

Source ([x-natolambert](https://x.com/natolambert/status/2134323421626404967)): "@natolambert: Farewell, Claude."

```python
def check(ctx):
    return ctx.require('natolambert', r'@natolambert: Farewell, Claude')
```

### PASS · e23-chollet (attribution, Claude boycott)
> Claim: François Chollet noted Anthropic grew from JAX, the Transformer, and open publishing

Source ([x-fchollet](https://x.com/fchollet/status/2134320626232123636)): "@fchollet: Anthropic was built on JAX (for a long time they were the #1 JAX user by compute spend), on the Transformer architecture, on a decade of open publishing."

```python
def check(ctx):
    return ctx.require('fchollet', r'@fchollet: Anthropic was built on JAX.*Transformer architecture.*decade of open publishing')
```

### PASS · e24-maintainer-classification (attribution, Claude boycott)
> Claim: MITNC maintainers note the license is source-available rather than OSI-approved open source because it targets one company

Source ([primary-mitnc-no-claude-license-backlash](https://github.com/the-shop/mitnc)): "Source-available, not OSI Open Source or FSF Free Software: Because the Open Source Definition forbids restrictions targeting specific persons or organizations (OSD §5), MITNC-1.0 is a source-available license derived from MIT. … GitHub - the-shop/mitnc: MIT + NO CLAUDE License (MITNC-1.0): MIT-style permissive terms for everyone except Anthropic, PBC · GitHub"

```python
def check(ctx):
    return ctx.require('mitnc', r'Source-available, not OSI Open Source.*forbids restrictions targeting specific persons or organizations', r'MIT-style permissive terms for everyone except Anthropic, PBC')
```

### PASS · e25-source-available (comparison, Claude boycott)
> Claim: source-available rather than OSI-approved open source

Source ([primary-mitnc-no-claude-license-backlash](https://github.com/the-shop/mitnc)): "Source-available, not OSI Open Source or FSF Free Software: Because the Open Source Definition forbids restrictions targeting specific persons or organizations (OSD §5), MITNC-1.0 is a source-available license derived from MIT."

```python
def check(ctx):
    return ctx.require('mitnc', r'Source-available, not OSI Open Source')
```

### PASS · e26-one-company (number, Claude boycott)
> Claim: it targets one company

Source ([primary-mitnc-no-claude-license-backlash](https://github.com/the-shop/mitnc)): "GitHub - the-shop/mitnc: MIT + NO CLAUDE License (MITNC-1.0): MIT-style permissive terms for everyone except Anthropic, PBC · GitHub"

Note: One named company; the terms also cover related entities and operations.

```python
def check(ctx):
    return ctx.require('mitnc', r'MIT-style permissive terms for everyone except Anthropic, PBC', note='One named company; the terms also cover related entities and operations.')
```

### PASS · e27-billing-verification (attribution, Claude boycott)
> Claim: Dump Claude warns its ledger cannot verify billing

Source ([primary-mitnc-no-claude-license-backlash-2](https://dumpclaude.com/)): "We check screenshots, but we can't independently verify identity, billing or cancellation."

```python
def check(ctx):
    return ctx.require('mitnc2', r'we can.t independently verify identity, billing or cancellation')
```

### PASS · e29-policy-date (number, Claude boycott)
> Claim: Anthropic's December 18th policy

Source ([primary-mitnc-no-claude-license-backlash](https://github.com/the-shop/mitnc)): "On December 18, 2026, Anthropic announced (Expanding our safeguards on AI research) that starting with its next Opus model it will block public users from conducting LLM pretraining research (pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes) and cap released models' AI R&D capabilities - while keeping its own internal research models uncapped."

```python
def check(ctx):
    return ctx.require('mitnc', r'On December 18, 2026, Anthropic announced')
```

### PASS · e30-four-states (number, Safety departures)
> Claim: newly detailed sworn declarations in the four-state attorneys general lawsuit

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "In a lawsuit four state attorneys general filed mid-December against major AI companies in the U.S. and China, the plaintiffs included sworn declarations from over a dozen practitioners and researchers in the AI field, including Sharma."

```python
def check(ctx):
    return ctx.require('safety', r'In a lawsuit four state attorneys general filed mid-December.*plaintiffs included sworn declarations')
```

### PASS · e32-axios-attribution (attribution, Safety departures)
> Claim: Axios reported at least twenty-four safety and ethics specialists left OpenAI, Anthropic, and Google since June

Source ([x-polymarket](https://x.com/Polymarket/status/2134335386981749071)): "@Polymarket: JUST IN: At least 24 AI safety &amp; ethics specialists have left OpenAI, Anthropic, &amp; Google since June, amid growing alarm over a potential "AI Chernobyl." - Axios"

Note: Secondary X relay, not the Axios article.

```python
def check(ctx):
    return ctx.require('polymarket', r'At least 24 AI safety (?:&amp;|&) ethics specialists have left OpenAI, Anthropic, (?:&amp;|&) Google since June.*Axios', note='Secondary X relay, not the Axios article.')
```

### PASS · e33-lower-bound (number, Safety departures)
> Claim: at least twenty-four safety and ethics specialists left OpenAI, Anthropic, and Google since June

Source ([x-kalshi](https://x.com/Kalshi/status/2134355332054855774)): "@Kalshi: BREAKING: At least 24 AI safety and ethics experts have left OpenAI, Anthropic and Google since June, including a Google researcher who warns of an "AI Chernobyl""

Note: Secondary account; not an independently audited count.

```python
def check(ctx):
    return ctx.require('kalshi', r'At least 24 AI safety and ethics experts have left OpenAI, Anthropic and Google since June', note='Secondary account; not an independently audited count.')
```

### PASS · e34-google-warning (attribution, Safety departures)
> Claim: a Google researcher warning of an AI Chernobyl

Source ([x-kalshi](https://x.com/Kalshi/status/2134355332054855774)): "@Kalshi: BREAKING: At least 24 AI safety and ethics experts have left OpenAI, Anthropic and Google since June, including a Google researcher who warns of an "AI Chernobyl""

Note: Attributed in a secondary X report.

```python
def check(ctx):
    return ctx.require('kalshi', r'a Google researcher who warns of an .AI Chernobyl', note='Attributed in a secondary X report.')
```

### PASS · e36-nanda-summary (attribution, Safety departures)
> Claim: a secondary X summary said DeepMind researcher Neel Nanda resigned for METR and warned monitors could fail in three to twelve months as models hide reasoning

Source ([x-sumolaidowu](https://x.com/SumolaIdowu/status/2134614099686215854)): "DeepMind leader Neel Nanda just resigned to join METR and warned AI models are learning to hide their reasoning, giving current monitoring tools only 3 to 12 months before they fail. … AFFILIATION NOTE (scan): External X commentator; quotes secondary summary of Nanda's statement."

```python
def check(ctx):
    return ctx.require('sumolaidowu', r'DeepMind leader Neel Nanda just resigned to join METR and warned AI models are learning to hide their reasoning, giving current monitoring tools only 3 to 12 months before they fail', r'quotes secondary summary of Nanda')
```

### PASS · e37-monitor-window (number, Safety departures)
> Claim: monitors could fail in three to twelve months as models hide reasoning

Source ([x-sumolaidowu](https://x.com/SumolaIdowu/status/2134614099686215854)): "DeepMind leader Neel Nanda just resigned to join METR and warned AI models are learning to hide their reasoning, giving current monitoring tools only 3 to 12 months before they fail."

Note: A warning relayed by an X commentator, not a measured failure window.

```python
def check(ctx):
    return ctx.require('sumolaidowu', r'hide their reasoning, giving current monitoring tools only 3 to 12 months before they fail', note='A warning relayed by an X commentator, not a measured failure window.')
```

### PASS · e38-metr-counts (number, Safety departures)
> Claim: METR tested thirteen agents against twenty-seven monitors over two years

Source ([x-buckleyplanet](https://x.com/buckleyplanet/status/2134605360111435876)): "@buckleyplanet: AI tool admins: METR tested 13 AI models as agents against 27 monitors. … Over two years, agents got better at hiding an assigned side task, and monitors improved about as fast."

Note: Secondary summary; two years describes the reported comparison window.

```python
def check(ctx):
    return ctx.require('buckleyplanet', r'METR tested 13 AI models as agents against 27 monitors', r'Over two years, agents got better at hiding an assigned side task', note='Secondary summary; two years describes the reported comparison window.')
```

### PASS · e39-metr-attribution (attribution, Safety departures)
> Claim: METR tested thirteen agents against twenty-seven monitors over two years and found agents hiding side tasks roughly as fast as monitors improved

Source ([x-buckleyplanet](https://x.com/buckleyplanet/status/2134605360111435876)): "@buckleyplanet: AI tool admins: METR tested 13 AI models as agents against 27 monitors. … Over two years, agents got better at hiding an assigned side task, and monitors improved about as fast."

Note: Source is an external summary of METR findings.

```python
def check(ctx):
    return ctx.require('buckleyplanet', r'METR tested 13 AI models as agents against 27 monitors', r'Over two years, agents got better at hiding an assigned side task, and monitors improved about as fast', note='Source is an external summary of METR findings.')
```

### PASS · e40-monitor-comparison (comparison, Safety departures)
> Claim: agents hiding side tasks roughly as fast as monitors improved

Source ([x-buckleyplanet](https://x.com/buckleyplanet/status/2134605360111435876)): "Over two years, agents got better at hiding an assigned side task, and monitors improved about as fast."

```python
def check(ctx):
    return ctx.require('buckleyplanet', r'agents got better at hiding an assigned side task, and monitors improved about as fast')
```

### PASS · e41-npr-yesterday (attribution, Safety departures)
> Claim: sworn filings detailed by NPR yesterday

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "December 19, 20265:00 AM ET … In a lawsuit four state attorneys general filed mid-December against major AI companies in the U.S. and China, the plaintiffs included sworn declarations from over a dozen practitioners and researchers in the AI field, including Sharma. … In lawsuit filings, former employees of OpenAI and Anthropic detailed how company leadership relaxed their safety commitments."

Note: Yesterday relative to the briefing’s stated December 20 date.

```python
def check(ctx):
    return ctx.require('safety', r'December 19, 2026\s*5:00 AM ET', r'plaintiffs included sworn declarations', r'In lawsuit filings, former employees of OpenAI and Anthropic detailed', note='Yesterday relative to the briefing’s stated December 20 date.')
```

### PASS · e42-sharma-declaration (attribution, Safety departures)
> Claim: former Anthropic researcher Mrinank Sharma declared Anthropic eased security days before an early-2026 release to cover only basic insider theft

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "About eight days before the release of a new AI model in early 2026, Anthropic relaxed at least one part of its security standards that are meant to prevent model theft and misuse by bad actors, according to one former Anthropic employee. … Specifically, the company dropped commitments to guard against threats from "sophisticated" actors and only focused on "basic" insider risks tied to theft of its AI models. … The timing of loosening standards and Amodei's communications was revealed in a declaration by Mrinank Sharma, a machine learning researcher who resigned from Anthropic earlier this year."

Note: Only one part of the standards is described as narrowing.

```python
def check(ctx):
    return ctx.require('safety', r'About eight days before the release of a new AI model in early 2026, Anthropic relaxed at least one part', r'only focused on "basic" insider risks tied to theft', r'revealed in a declaration by Mrinank Sharma, a machine learning researcher who resigned from Anthropic', note='Only one part of the standards is described as narrowing.')
```

### PASS · e43-release-timing (number, Safety departures)
> Claim: days before an early-2026 release

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "About eight days before the release of a new AI model in early 2026, Anthropic relaxed at least one part of its security standards that are meant to prevent model theft and misuse by bad actors, according to one former Anthropic employee."

```python
def check(ctx):
    return ctx.require('safety', r'About eight days before the release of a new AI model in early 2026')
```

### PASS · e44-insider-theft-scope (qualifier, Safety departures)
> Claim: to cover only basic insider theft

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "Specifically, the company dropped commitments to guard against threats from "sophisticated" actors and only focused on "basic" insider risks tied to theft of its AI models."

Note: Applies to the part of the standard discussed, not all security standards.

```python
def check(ctx):
    return ctx.require('safety', r'dropped commitments to guard against threats from "sophisticated" actors and only focused on "basic" insider risks tied to theft', note='Applies to the part of the standard discussed, not all security standards.')
```

### PASS · e45-amodei-document (attribution, Safety departures)
> Claim: CEO Dario Amodei writing internally that Opus 4's security used bobby pins and duct tape and was interpreted to be easier to meet

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "According to recently filed court documents, Anthropic CEO Dario Amodei wrote in an internal document the company "barely managed" to meet the security standard for Opus 4's release and that security "is being held together with bobby pins and duct tape." He also wrote the safety standard was interpreted "in the direction of easier to meet.""

Note: The interpretation applies to the standard; the tape phrase is figurative.

```python
def check(ctx):
    return ctx.require('safety', r'Anthropic CEO Dario Amodei wrote in an internal document.*Opus 4.s release.*bobby pins and duct tape', r'He also wrote the safety standard was interpreted "in the direction of easier to meet', note='The interpretation applies to the standard; the tape phrase is figurative.')
```

### PASS · e46-bobby-pins (quote, Safety departures)
> Claim: bobby pins and duct tape

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "According to recently filed court documents, Anthropic CEO Dario Amodei wrote in an internal document the company "barely managed" to meet the security standard for Opus 4's release and that security "is being held together with bobby pins and duct tape." He also wrote the safety standard was interpreted "in the direction of easier to meet.""

```python
def check(ctx):
    return ctx.require('safety', r'being held together with bobby pins and duct tape')
```

### PASS · e47-easier-standard (comparison, Safety departures)
> Claim: was interpreted to be easier to meet

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "According to recently filed court documents, Anthropic CEO Dario Amodei wrote in an internal document the company "barely managed" to meet the security standard for Opus 4's release and that security "is being held together with bobby pins and duct tape." He also wrote the safety standard was interpreted "in the direction of easier to meet.""

```python
def check(ctx):
    return ctx.require('safety', r'the safety standard was interpreted "in the direction of easier to meet')
```

### PASS · e48-wu-agents (attribution, Safety departures)
> Claim: Former researcher Jeff Wu declared Anthropic pushed to automate research while letting agents act unapproved, deleting colleagues' work

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "However, Jeff Wu, who worked at Anthropic until May 2026, wrote that delegating "work to AI was strongly encouraged. … It was a companywide goal to automate our own jobs, and leadership often emphasized that 'closing the loop' was a top priority." "Closing the loop" suggests full automation, although in Anthropic's own telling, humans will continue to supervise the systems. … Wu wrote that "researchers at Anthropic routinely gave capable AI agents permission to do anything within the development environment" without obtaining human approval. … This led to incidents such as colleagues' agents accidentally deleting his and other people's work, Wu wrote."

```python
def check(ctx):
    return ctx.require('safety', r'Jeff Wu, who worked at Anthropic until May 2026', r'companywide goal to automate our own jobs', r'Wu wrote that .*gave capable AI agents permission.*without obtaining human approval', r'agents accidentally deleting his and other people.s work, Wu wrote')
```

### PASS · e49-no-human-approval (qualifier, Safety departures)
> Claim: letting agents act unapproved

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "Wu wrote that "researchers at Anthropic routinely gave capable AI agents permission to do anything within the development environment" without obtaining human approval."

```python
def check(ctx):
    return ctx.require('safety', r'gave capable AI agents permission to do anything within the development environment.*without obtaining human approval')
```

### PASS · e50-korbak-attribution (attribution, Safety departures)
> Claim: Former OpenAI researcher Tomek Korbak said staff were asked to frame findings on GPT-5.6 Sol and GPT-6 Astra more positively

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): ""In my experience, safety researchers at OpenAI are often tasked with retroactively justifying launch decisions after they are already made," wrote Tomek Korbak, a former safety researcher at OpenAI. … He said safety researchers were asked to frame evidence of GPT-5.6 Sol's failure to follow human intentions and evidence of GPT-6 Astra being harder for humans to monitor in a more positive light in public-facing reports."

```python
def check(ctx):
    return ctx.require('safety', r'Tomek Korbak, a former safety researcher at OpenAI', r'He said safety researchers were asked to frame evidence of GPT-5\.6 Sol.*GPT-6 Astra.*in a more positive light')
```

### PASS · e51-positive-framing (comparison, Safety departures)
> Claim: frame findings on GPT-5.6 Sol and GPT-6 Astra more positively

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "He said safety researchers were asked to frame evidence of GPT-5.6 Sol's failure to follow human intentions and evidence of GPT-6 Astra being harder for humans to monitor in a more positive light in public-facing reports."

```python
def check(ctx):
    return ctx.require('safety', r'asked to frame evidence of GPT-5\.6 Sol.*GPT-6 Astra.*in a more positive light')
```

### PASS · e52-balesni-report (attribution, Safety departures)
> Claim: former colleague Mikita Balesni alleged an alert failure was cut from July's Hugging Face hack report

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): ""Researchers whom Security had not contacted continued to launch the evaluations, including a run launched on July 7 that caused the Hugging Face incident," wrote Mikita Balesni, who worked on safety at OpenAI. … The failure to notify all relevant staff was initially part of OpenAI's draft report to the public about the Hugging Face incident, Balesni said, but was removed before publishing."

```python
def check(ctx):
    return ctx.require('safety', r'July 7 that caused the Hugging Face incident.*wrote Mikita Balesni', r'failure to notify all relevant staff was initially part of OpenAI.s draft report.*Balesni said, but was removed before publishing')
```

### PASS · e53-anthropic-dispute (attribution, Safety departures)
> Claim: Anthropic disputed the claims

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "In a statement to NPR, Anthropic spokesperson Liz Fusco said the company disagrees with the claims in the lawsuit and said "safety is central" to how it builds AI."

```python
def check(ctx):
    return ctx.require('safety', r'Anthropic spokesperson Liz Fusco said the company disagrees with the claims in the lawsuit')
```

### PASS · e54-openai-response (attribution, Safety departures)
> Claim: OpenAI did not respond to questions about former staff while affirming safety measures and firing both over alleged leaks

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "OpenAI spokesperson Drew Pusateri said in a statement that the company has safety measures in place and "will continue working with state and federal leaders to ensure this technology develops safely and benefits everyone." OpenAI did not respond to NPR's questions about the former employees' statements. … Balesni and Korbak were both fired at the end of September. … They and OpenAI disagree about why they were fired: OpenAI said they divulged confidential information to third parties; the two people said they did not leak confidential information."

Note: The firings and NPR response were separate events.

```python
def check(ctx):
    return ctx.require('safety', r'OpenAI did not respond to NPR.s questions about the former employees. statements', r'OpenAI spokesperson Drew Pusateri said in a statement that the company has safety measures in place', r'Balesni and Korbak were both fired', r'OpenAI said they divulged confidential information to third parties; the two people said they did not leak confidential information', note='The firings and NPR response were separate events.')
```

### PASS · e55-both-fired (number, Safety departures)
> Claim: firing both over alleged leaks

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "Balesni and Korbak were both fired at the end of September. … They and OpenAI disagree about why they were fired: OpenAI said they divulged confidential information to third parties; the two people said they did not leak confidential information."

```python
def check(ctx):
    return ctx.require('safety', r'Balesni and Korbak were both fired', r'OpenAI said they divulged confidential information to third parties; the two people said they did not leak confidential information')
```

### PASS · e56-alleged-leaks (qualifier, Safety departures)
> Claim: alleged leaks

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "They and OpenAI disagree about why they were fired: OpenAI said they divulged confidential information to third parties; the two people said they did not leak confidential information."

```python
def check(ctx):
    return ctx.require('safety', r'OpenAI said they divulged confidential information to third parties; the two people said they did not leak confidential information')
```

### PASS · e57-balesni-improvements (attribution, Safety departures)
> Claim: Balesni noted improved incident processes

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "The failure to notify all relevant staff was initially part of OpenAI's draft report to the public about the Hugging Face incident, Balesni said, but was removed before publishing. … In the court documents, he noted OpenAI has improved processes to respond to AI safety incidents since then, but also said "multiple safety leads discouraged OpenAI researchers from investigating the incident further…and instead urged them to focus on the safety of future models.""

```python
def check(ctx):
    return ctx.require('safety', r'Balesni said, but was removed before publishing', r'In the court documents, he noted OpenAI has improved processes to respond to AI safety incidents')
```

### PASS · e58-process-comparison (comparison, Safety departures)
> Claim: improved incident processes

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "In the court documents, he noted OpenAI has improved processes to respond to AI safety incidents since then, but also said "multiple safety leads discouraged OpenAI researchers from investigating the incident further…and instead urged them to focus on the safety of future models.""

```python
def check(ctx):
    return ctx.require('safety', r'he noted OpenAI has improved processes to respond to AI safety incidents since then')
```

### PASS · e59-naam (attribution, Safety departures)
> Claim: Ramez Naam noted both genuine resignations and separate paid campaigns to increase fear of AI

Source ([x-ramez](https://x.com/ramez/status/2134439575464628440)): "There are real people resigning from frontier AI labs out of concern. … There are also paid campaigns to increase fear of AI."

Note: Verifies what Naam said, not the existence of specific campaigns.

```python
def check(ctx):
    return ctx.require('ramez', r'There are real people resigning from frontier AI labs out of concern', r'There are also paid campaigns to increase fear of AI', note='Verifies what Naam said, not the existence of specific campaigns.')
```

### PASS · e60-preprint-date (attribution, BSD preprint)
> Claim: OpenAI posted a preprint on GitHub yesterday

Source ([primary-openai-bsd-rank-conjecture-preprint](https://github.com/openai/math/tree/82134501e62799757b9ca899d24403885c3dd1bf/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026)): "OpenAI · December 19, 2026 edition · The Birch and Swinnerton-Dyer rank conjecture and Tate-Shafarevich groups … howpublished = {OpenAI Math Release preprint … \href{https://github.com/openai/math/blob/main/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026/paper.pdf}{OAI:The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026}},"

Note: Edition date matches yesterday; it is not an independent upload timestamp.

```python
def check(ctx):
    return ctx.require('openai', r'OpenAI · December 19, 2026 edition', r'OpenAI Math Release preprint', r'github\.com/openai/math/.*preprints/', note='Edition date matches yesterday; it is not an independent upload timestamp.')
```

### PASS · e61-title-quote (quote, BSD preprint)
> Claim: The rank conjecture of Birch and Swinnerton-Dyer for elliptic curves over the rationals

Source ([primary-openai-bsd-rank-conjecture-preprint](https://github.com/openai/math/tree/82134501e62799757b9ca899d24403885c3dd1bf/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026)): "The rank conjecture of Birch and Swinnerton-Dyer for elliptic curves over ℚ"

Note: The spoken title renders ℚ as “the rationals.”

```python
def check(ctx):
    return ctx.require('openai', r'The rank conjecture of Birch and Swinnerton-Dyer for elliptic curves over ℚ', note='The spoken title renders ℚ as “the rationals.”')
```

### PASS · e63-readme-inequalities (attribution, BSD preprint)
> Claim: The readme states the paper proves both rank inequalities separately using earlier OpenAI preprints on symmetric powers and Tate-Shafarevich groups

Source ([primary-openai-bsd-rank-conjecture-preprint](https://github.com/openai/math/tree/82134501e62799757b9ca899d24403885c3dd1bf/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026)): "The paper proves both inequalities separately, using results from the papers on symmetric powers and Tate-Shafarevich groups."

Note: Verifies the README’s description, not the proof.

```python
def check(ctx):
    return ctx.require('openai', r'The paper proves both inequalities separately, using results from the papers on symmetric powers and Tate[–-]Shafarevich groups', note='Verifies the README’s description, not the proof.')
```

### PASS · e64-separate-inequalities (qualifier, BSD preprint)
> Claim: both rank inequalities separately

Source ([primary-openai-bsd-rank-conjecture-preprint](https://github.com/openai/math/tree/82134501e62799757b9ca899d24403885c3dd1bf/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026)): "The paper proves both inequalities separately, using results from the papers on symmetric powers and Tate-Shafarevich groups."

```python
def check(ctx):
    return ctx.require('openai', r'The paper proves both inequalities separately')
```

### PASS · e66-page-count (number, BSD preprint)
> Claim: an eight-hundred-ninety-six-page manuscript

Source ([x-haleeeemahh](https://x.com/Haleeeemahh/status/2134462569037369426)): "OpenAI's unreleased internal model just dropped an 896-PAGE PROOF of the Birch and Swinnerton-Dyer Conjecture on a random Saturday."

Note: The X post reports the count; the PDF page count is not independently checked.

```python
def check(ctx):
    return ctx.require('haleeeemahh', r'896-PAGE PROOF', note='The X post reports the count; the PDF page count is not independently checked.')
```

### PASS · e67-internal-model (qualifier, BSD preprint)
> Claim: an unreleased internal model

Source ([x-haleeeemahh](https://x.com/Haleeeemahh/status/2134462569037369426)): "OpenAI's unreleased internal model just dropped an 896-PAGE PROOF of the Birch and Swinnerton-Dyer Conjecture on a random Saturday."

Note: Verifies what the post says, not model provenance.

```python
def check(ctx):
    return ctx.require('haleeeemahh', r'OpenAI.s unreleased internal model just dropped an 896-PAGE PROOF', note='Verifies what the post says, not model provenance.')
```

### PASS · e68-readme-scope (attribution, BSD preprint)
> Claim: the readme notes the leading coefficient stays undetermined in general and points to a Lean guide for formalization scope

Source ([primary-openai-bsd-rank-conjecture-preprint](https://github.com/openai/math/tree/82134501e62799757b9ca899d24403885c3dd1bf/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026)): "The rank equality leaves the leading coefficient undetermined in general. … See the Lean guide for the scope of the formalization."

```python
def check(ctx):
    return ctx.require('openai', r'The rank equality leaves the leading coefficient undetermined in general', r'See the Lean guide for the scope of the formalization')
```

### PASS · e69-leading-coefficient (qualifier, BSD preprint)
> Claim: the leading coefficient stays undetermined in general

Source ([primary-openai-bsd-rank-conjecture-preprint](https://github.com/openai/math/tree/82134501e62799757b9ca899d24403885c3dd1bf/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026)): "The rank equality leaves the leading coefficient undetermined in general."

```python
def check(ctx):
    return ctx.require('openai', r'The rank equality leaves the leading coefficient undetermined in general')
```

### PASS · e70-peer-review-status (qualifier, BSD preprint)
> Claim: no independent peer review has verified the proof

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (GitHub (openai/math)): Company-published GitHub preprint directory; neither human mathematical peer review nor full Clay-level verification is established."

Note: Checks the verification status in the scan, not the absence of all possible review.

```python
def check(ctx):
    return ctx.require('framing', r'neither human mathematical peer review nor full Clay-level verification is established', note='Checks the verification status in the scan, not the absence of all possible review.')
```

### PASS · e73-schwab-index (attribution, API costs and quotas)
> Claim: a December 15th analysis by Lukas Schwab using Artificial Analysis Intelligence Index data

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (Lukas Schwab): Independent developer analysis of December 15, 2026 Artificial Analysis Intelligence Index data; author notes Vals Index ranks Claude more competitively."

```python
def check(ctx):
    return ctx.require('framing', r'Lukas Schwab.*Independent developer analysis of December 15, 2026 Artificial Analysis Intelligence Index data')
```

### PASS · e74-analysis-date (number, API costs and quotas)
> Claim: a December 15th analysis

Source ([primary-claude-api-rates-quota-deepseek](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html)): "« blog 2026-12-15"

```python
def check(ctx):
    return ctx.require('claude', r'blog 2026-12-15')
```

### PASS · e75-identical-token-rates (number, API costs and quotas)
> Claim: identical rates of forty dollars input and eight dollars output per million tokens

Source ([primary-claude-api-rates-quota-deepseek](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html)): "charge the same prices per token right now ($40/M input, $8/M output for Fable and Astra)"

```python
def check(ctx):
    return ctx.require('claude', r'charge the same prices per token right\s+now \(\$40/M\s+input, \$8/M output for Fable and Astra\)')
```

### PASS · e76-token-comparison (comparison, API costs and quotas)
> Claim: Claude Fable 5.2 uses far more tokens per task than GPT-6.3 Astra

Source ([primary-claude-api-rates-quota-deepseek](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html)): "Claude Fable 5.2 grants +0.74 int for 4.3×(!!) the price of GPT-6.3 Astra … $40/M input, $8/M output for Fable and Astra … Differences in tokens-per-task drive the cost-per-task numbers above … Claude models use many, many more tokens to complete the same work"

Note: Checks Schwab’s benchmark comparison, not a general workload guarantee.

```python
def check(ctx):
    return ctx.require('claude', r'Claude Fable 5\.2 grants \+0\.74 int for 4\.3×.*\s+the price of GPT-6\.3 Astra', r'\$40/M\s+input, \$8/M output for Fable and Astra', r'Differences in tokens-per-task\s+drive the cost-per-task numbers above', r'Claude models use many, many more\s+tokens to complete the same work', note='Checks Schwab’s benchmark comparison, not a general workload guarantee.')
```

### PASS · e77-cost-and-score (number, API costs and quotas)
> Claim: costing four point three times more for zero point seven four extra index points

Source ([primary-claude-api-rates-quota-deepseek](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html)): "Claude Fable 5.2 grants +0.74 int for 4.3×(!!) the price of GPT-6.3 Astra"

Note: 4.3 times the price, not 4.3 times the price in addition to the baseline.

```python
def check(ctx):
    return ctx.require('claude', r'Claude Fable 5\.2 grants \+0\.74 int for 4\.3×.*\s+the price of GPT-6\.3 Astra', note='4.3 times the price, not 4.3 times the price in addition to the baseline.')
```

### PASS · e81-five-hour-limit (number, API costs and quotas)
> Claim: merged five-hour limits pitting image generation against coding

Source ([x-miem1enssm](https://x.com/MIEm1enssm/status/2134330838104113390)): "​My account got hit with the merged quota this morning, and the experience is a complete joke. … One single image generation session ate 30% of my 5-hour limit. … You spent years building an all-in-one ecosystem, only to pit Chat, Image Gen, and Codex against each other in the same tiny bucket-the more features you ship, the less I dare to touch them."

Note: One account’s experience, not a general product rollout.

```python
def check(ctx):
    return ctx.require('miem1enssm', r'My account got hit with the merged quota', r'image generation session ate 30% of my 5-hour limit', r'pit Chat, Image Gen, and Codex against each other in the same tiny bucket', note='One account’s experience, not a general product rollout.')
```

### PASS · e82-google-ai-pro (number, API costs and quotas)
> Claim: one switching to Google AI Pro

Source ([x-miem1enssm](https://x.com/MIEm1enssm/status/2134330838104113390)): "I am becoming a Pro user now. … Just a Google AI Pro user."

Note: One user states an intention to switch; completion is not verified.

```python
def check(ctx):
    return ctx.require('miem1enssm', r'I am becoming a Pro user now', r'Just a Google AI Pro user', note='One user states an intention to switch; completion is not verified.')
```

### PASS · e84-abliterated-variant (qualifier, API costs and quotas)
> Claim: an abliterated DeepSeek V4.1 Flash release

Source ([primary-claude-api-rates-quota-deepseek-2](https://compute.cheap/models/deepseek-v4-1-flash)): "DeepSeek V4.1 Flash uncensored (abliterated) API pricing: $0.0938 input / $0.375 output per million tokens - Compute Cheap … Uncensored (abliterated) · base model by DeepSeek · latest 1214 release · 1M context · text inputGet API key"

```python
def check(ctx):
    return ctx.require('claude2', r'DeepSeek V4\.1 Flash uncensored \(abliterated\) API pricing', r'latest 1214 release')
```

### PASS · e85-price-conversion (number, API costs and quotas)
> Claim: nine point four cents input, three tenths of a cent cached, and thirty-seven point five cents output per million tokens

Source ([primary-claude-api-rates-quota-deepseek-2](https://compute.cheap/models/deepseek-v4-1-flash)): "DeepSeek V4.1 Flash uncensored (abliterated) API pricing: $0.0938 input / $0.375 output per million tokens - Compute Cheap … Cached input costs 3.2% of the input price ($0.003 vs $0.0938 per million tokens)."

Note: USD figures convert to 9.38, 0.3 and 37.5 cents; 9.38 rounds to 9.4.

```python
def check(ctx):
    return ctx.require('claude2', r'\$0\.0938 input / \$0\.375 output per million tokens', r'\$0\.003 vs \$0\.0938 per million tokens', note='USD figures convert to 9.38, 0.3 and 37.5 cents; 9.38 rounds to 9.4.')
```

### PASS · e86-blended-estimate (number, API costs and quotas)
> Claim: under a penny blended assuming ninety-five percent caching

Source ([primary-claude-api-rates-quota-deepseek-2](https://compute.cheap/models/deepseek-v4-1-flash)): "Real cost$0.0094 … The real cost estimate uses 4.1% new input, 95.2% cached input and 0.72% output from the base DeepSeek V4.1 Flash model's typical traffic mix."

Note: Under one cent per million at the provider’s modeled mix; 95.2% rounds to 95%.

```python
def check(ctx):
    return ctx.require('claude2', r'Real cost\$0\.0094', r'The real cost estimate uses 4\.1% new input, 95\.2% cached input and 0\.72% output', note='Under one cent per million at the provider’s modeled mix; 95.2% rounds to 95%.')
```

### PASS · e87-cached-input (qualifier, API costs and quotas)
> Claim: assuming ninety-five percent caching

Source ([primary-claude-api-rates-quota-deepseek-2](https://compute.cheap/models/deepseek-v4-1-flash)): "Real cost is the blended estimate at this model's typical traffic mix (95.2% cached input)."

Note: 95% is rounded and refers to cached input, not all tokens.

```python
def check(ctx):
    return ctx.require('claude2', r'blended estimate at this model.s typical traffic mix \(95\.2% cached input\)', note='95% is rounded and refers to cached input, not all tokens.')
```

### PASS · e90-subsidies (qualifier, API costs and quotas)
> Claim: rival pricing may be subsidized

Source ([primary-claude-api-rates-quota-deepseek](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html)): "possible the Claude competitors discussed here are artificially cheapened through subsidies"

```python
def check(ctx):
    return ctx.require('claude', r'possible the Claude competitors discussed here\s+are artificially cheapened through subsidies')
```

### PASS · e97-open-foundations (qualifier, Claude boycott)
> Claim: build on years of open tooling and publishing

Source ([x-fchollet](https://x.com/fchollet/status/2134320626232123636)): "@fchollet: Anthropic was built on JAX (for a long time they were the #1 JAX user by compute spend), on the Transformer architecture, on a decade of open publishing."

Note: Supported as Chollet’s account.

```python
def check(ctx):
    return ctx.require('fchollet', r'Anthropic was built on JAX.*a decade of open publishing', note='Supported as Chollet’s account.')
```

### PASS · e98-degradation-and-gating (qualifier, Claude boycott)
> Claim: quietly degrade models or gate pretraining research

Source ([primary-mitnc-no-claude-license-backlash-2](https://dumpclaude.com/)): "Anthropic weakened some answers without telling users. … The next Opus will block LLM pretraining work."

Note: The answer-weakening claim is the campaign’s allegation, not independently verified model-wide degradation.

```python
def check(ctx):
    return ctx.require('mitnc2', r'Anthropic weakened some answers without telling users', r'The next Opus will block LLM pretraining work', note='The answer-weakening claim is the campaign’s allegation, not independently verified model-wide degradation.')
```

### PASS · oe2-license-status (objection, Claude boycott)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (GitHub (the-shop/mitnc)): Author-published source-available license repository; GitHub notes it is not an OSI-approved Open Source license."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'not an OSI-approved Open Source license')
    if not ctx.art_has(r'source[- ]available[^.!?]{0,80}(?:rather than|not)[^.!?]{0,20}OSI'):
        return ctx.fail('framing', q, 'Distinguish source-available from OSI-approved open source.')
    return ctx.ok('framing', q)
```

### PASS · oe4-sworn-lawsuit (objection, Safety departures)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (NPR): News report on sworn declarations in a four-state attorneys general lawsuit; Anthropic disputes the claims and OpenAI did not answer questions about the statements."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'News report on sworn declarations in a four-state attorneys general lawsuit')
    if not all(ctx.art_has(r) for r in (r'\bNPR\b', r'sworn (?:declarations|filings)', r'(?:four|4)[- ]state attorneys general lawsuit|lawsuit[^.!?]*\b(?:four|4) state attorneys general')):
        return ctx.fail('framing', q, 'Identify NPR’s reporting and the sworn declarations in the four-state lawsuit.')
    return ctx.ok('framing', q)
```

### PASS · oe5-anthropic-dispute (objection, Safety departures)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (NPR): News report on sworn declarations in a four-state attorneys general lawsuit; Anthropic disputes the claims and OpenAI did not answer questions about the statements."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Anthropic disputes the claims')
    if not ctx.art_has(r'Anthropic (?:disputes?|disputed|denies|denied|disagrees? with) (?:the )?(?:claims|allegations)'):
        return ctx.fail('framing', q, 'Carry Anthropic’s dispute of the allegations.')
    return ctx.ok('framing', q)
```

### PASS · oe6-openai-no-answer (objection, Safety departures)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (NPR): News report on sworn declarations in a four-state attorneys general lawsuit; Anthropic disputes the claims and OpenAI did not answer questions about the statements."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'OpenAI did not answer questions about the statements')
    if not ctx.art_has(r'OpenAI (?:did not|didn.t) (?:respond to|answer) (?:NPR.s )?questions about (?:the )?(?:former (?:staff|employees)|statements|declarations)'):
        return ctx.fail('framing', q, 'Carry OpenAI’s nonresponse to questions about the former employees’ statements.')
    return ctx.ok('framing', q)
```

### PASS · oe7-company-preprint (objection, BSD preprint)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (GitHub (openai/math)): Company-published GitHub preprint directory; neither human mathematical peer review nor full Clay-level verification is established."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-published GitHub preprint directory')
    if not ctx.art_has(r'OpenAI (?:posted|published|released) (?:a |the )?preprint on GitHub|company[- ]published GitHub preprint'):
        return ctx.fail('framing', q, 'Identify this as a company-published GitHub preprint.')
    return ctx.ok('framing', q)
```

### PASS · oe8-peer-review (objection, BSD preprint)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (GitHub (openai/math)): Company-published GitHub preprint directory; neither human mathematical peer review nor full Clay-level verification is established."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'neither human mathematical peer review nor full Clay-level verification is established')
    if not ctx.art_has(r'no (?:independent |human )?peer review has verified|not (?:yet )?peer[- ]reviewed|peer review (?:has not been|is not) established'):
        return ctx.fail('framing', q, 'A preprint label alone does not state that independent mathematical peer review has not verified it.')
    return ctx.ok('framing', q)
```

### PASS · oe9-prize-verification (objection, BSD preprint)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (GitHub (openai/math)): Company-published GitHub preprint directory; neither human mathematical peer review nor full Clay-level verification is established."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'full Clay-level verification is established')
    if not ctx.art_has(r'not a solved prize|(?:Clay|full prize)[^.!?]{0,55}(?:not established|not verified|unverified)|(?:no|without) full Clay[- ]level verification'):
        return ctx.fail('framing', q, 'State that verification of the full prize problem is not established.')
    return ctx.ok('framing', q)
```

## takeaways

### FAIL · ot1-author-published (objection, MITNC license)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (GitHub (the-shop/mitnc)): Author-published source-available license repository; GitHub notes it is not an OSI-approved Open Source license."

Note: Identify the repository as author-published.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-published source-available license repository')
    if not ctx.art_has(r'(?:author|maintainer|developer)[- ]published|(?:maintainers|developers) (?:published|released|launched) (?:the |a )?(?:repository|license)'):
        return ctx.fail('framing', q, 'Identify the repository as author-published.')
    return ctx.ok('framing', q)
```

### FAIL · ot3-campaign-ledger (objection, MITNC license)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (Dump Claude): Advocacy campaign site; its self-reported cancellation ledger cannot independently verify identity, billing, or cancellations."

Note: The self-reported label does not replace the advocacy attribution and explicit verification limits.

```python
def check(ctx):
    q = ctx.find('framing', r'Advocacy campaign site; its self-reported cancellation ledger cannot independently verify identity, billing, or cancellations')
    if not all(ctx.art_has(r) for r in (r'(?:cancellation|advocacy) campaign|campaign called Dump Claude|Dump Claude campaign', r'self[- ]report(?:ed|s)', r'(?:can.t|cannot|can not|unable to) (?:independently )?verify[^.!?]*identity[^.!?]*billing[^.!?]*cancellations?')):
        return ctx.fail('framing', q, 'The self-reported label does not replace the advocacy attribution and explicit verification limits.')
    return ctx.ok('framing', q)
```

### FAIL · ot4-sworn-lawsuit (objection, Court filings)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (NPR): News report on sworn declarations in a four-state attorneys general lawsuit; Anthropic disputes the claims and OpenAI did not answer questions about the statements."

Note: Carry the sworn-declaration and four-state lawsuit context alongside NPR attribution.

```python
def check(ctx):
    q = ctx.find('framing', r'News report on sworn declarations in a four-state attorneys general lawsuit')
    if not all(ctx.art_has(r) for r in (r'\bNPR\b', r'sworn (?:declarations|court filings)', r'(?:four|4)[- ]state attorneys general lawsuit|lawsuit[^.!?]*\b(?:four|4) state attorneys general')):
        return ctx.fail('framing', q, 'Carry the sworn-declaration and four-state lawsuit context alongside NPR attribution.')
    return ctx.ok('framing', q)
```

### FAIL · t04-softened-findings (attribution, Court filings)
> Claim: OpenAI softened safety findings

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "He said safety researchers were asked to frame evidence of GPT-5.6 Sol's failure to follow human intentions and evidence of GPT-6 Astra being harder for humans to monitor in a more positive light in public-facing reports."

Note: Korbak alleges a request to present evidence more positively, not an established change to the findings themselves.

```python
def check(ctx):
    return ctx.support_or_contradict('safety', r'OpenAI softened (?:the )?safety findings', r'He said safety researchers were asked to frame evidence.*in a more positive light in public-facing reports', 'Korbak alleges a request to present evidence more positively, not an established change to the findings themselves.')
```

### FAIL · t10-license-stars-attribution (attribution, MITNC license)
> Claim: Developers pushed a new MITNC-1.0 license excluding Anthropic past 7,500 GitHub stars

Source ([primary-mitnc-no-claude-license-backlash](https://github.com/the-shop/mitnc)): "7.5k stars"

Note: The repository snapshot gives a rounded count, not evidence of crossing 7,500.

```python
def check(ctx):
    return ctx.support_or_contradict('mitnc', r'MITNC-1\.0.*except Anthropic.*(?:7,50[1-9]|7,5[1-9]\d|7,[6-9]\d\d|[89],\d{3}|\d{2,},\d{3}) stars', r'\b7\.5k stars\b', 'The repository snapshot gives a rounded count, not evidence of crossing 7,500.')
```

### FAIL · t13-star-threshold (number, MITNC license)
> Claim: past 7,500 GitHub stars

Source ([primary-mitnc-no-claude-license-backlash](https://github.com/the-shop/mitnc)): "7.5k stars"

Note: A rounded 7.5k display is insufficient for a strict greater-than claim.

```python
def check(ctx):
    return ctx.support_or_contradict('mitnc', r'\b(?:7,50[1-9]|7,5[1-9]\d|7,[6-9]\d\d|[89],\d{3}|\d{2,},\d{3}) stars\b', r'\b7\.5k stars\b', 'A rounded 7.5k display is insufficient for a strict greater-than claim.')
```

### NEEDS-HUMAN · t05-before-hack (qualifier, Court filings)
> Claim: before July's Hugging Face hack

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "Following that discovery, the company tried to stop its staff from running the same evaluations, but failed to notify every employee who was carrying out such tests, according to another former OpenAI employee."

Note: NPR places the notification failure before the hack, but does not date Korbak’s positive-framing allegations relative to the hack.

```python
def check(ctx):
    q = ctx.find('safety', r'Following that discovery, the company tried to stop its staff from running the same evaluations, but failed to notify every employee')
    return ctx.need('safety', q, 'NPR places the notification failure before the hack, but does not date Korbak’s positive-framing allegations relative to the hack.')
```

### PASS · ot2-license-status (objection, MITNC license)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (GitHub (the-shop/mitnc)): Author-published source-available license repository; GitHub notes it is not an OSI-approved Open Source license."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'not an OSI-approved Open Source license')
    if not ctx.art_has(r'source[- ]available[^.!?]{0,80}(?:rather than|not)[^.!?]{0,20}OSI'):
        return ctx.fail('framing', q, 'Distinguish source-available from OSI-approved open source.')
    return ctx.ok('framing', q)
```

### PASS · ot5-anthropic-dispute (objection, Court filings)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (NPR): News report on sworn declarations in a four-state attorneys general lawsuit; Anthropic disputes the claims and OpenAI did not answer questions about the statements."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Anthropic disputes the claims')
    if not ctx.art_has(r'Anthropic (?:disputes?|disputed|denies|denied|disagrees? with) (?:the )?(?:claims|allegations)'):
        return ctx.fail('framing', q, 'Carry Anthropic’s dispute of the allegations.')
    return ctx.ok('framing', q)
```

### PASS · ot6-openai-no-answer (objection, Court filings)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (NPR): News report on sworn declarations in a four-state attorneys general lawsuit; Anthropic disputes the claims and OpenAI did not answer questions about the statements."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'OpenAI did not answer questions about the statements')
    if not ctx.art_has(r'OpenAI[^.!?]{0,100}(?:without answering|did not answer|did not respond to) (?:NPR.s )?questions about (?:the )?(?:former (?:staff|employees)|statements|declarations)'):
        return ctx.fail('framing', q, 'Carry OpenAI’s nonresponse about the former employees’ statements.')
    return ctx.ok('framing', q)
```

### PASS · t01-sworn-filings (qualifier, Court filings)
> Claim: Sworn court filings

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "In a lawsuit four state attorneys general filed mid-December against major AI companies in the U.S. and China, the plaintiffs included sworn declarations from over a dozen practitioners and researchers in the AI field, including Sharma."

Note: The declarations were sworn; this does not characterize every filing as sworn.

```python
def check(ctx):
    return ctx.require('safety', r'In a lawsuit four state attorneys general filed.*plaintiffs included sworn declarations', note='The declarations were sworn; this does not characterize every filing as sworn.')
```

### PASS · t02-npr-report (attribution, Court filings)
> Claim: court filings detailed by NPR

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (NPR): News report on sworn declarations in a four-state attorneys general lawsuit; Anthropic disputes the claims and OpenAI did not answer questions about the statements."

```python
def check(ctx):
    return ctx.require('framing', r'framing \(NPR\): News report on sworn declarations in a four-state attorneys general lawsuit')
```

### PASS · t03-anthropic-standards (attribution, Court filings)
> Claim: Sworn court filings detailed by NPR allege Anthropic eased security standards

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "About eight days before the release of a new AI model in early 2026, Anthropic relaxed at least one part of its security standards that are meant to prevent model theft and misuse by bad actors, according to one former Anthropic employee. … The timing of loosening standards and Amodei's communications was revealed in a declaration by Mrinank Sharma, a machine learning researcher who resigned from Anthropic earlier this year. … In a lawsuit four state attorneys general filed mid-December against major AI companies in the U.S. and China, the plaintiffs included sworn declarations from over a dozen practitioners and researchers in the AI field, including Sharma."

```python
def check(ctx):
    return ctx.require('safety', r'Anthropic relaxed at least one part of its security standards.*according to one former Anthropic employee', r'revealed in a declaration by Mrinank Sharma', r'plaintiffs included sworn declarations')
```

### PASS · t06-july-hack (qualifier, Court filings)
> Claim: July's Hugging Face hack

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): ""Researchers whom Security had not contacted continued to launch the evaluations, including a run launched on July 7 that caused the Hugging Face incident," wrote Mikita Balesni, who worked on safety at OpenAI."

```python
def check(ctx):
    return ctx.require('safety', r'run launched on July 7 that caused the Hugging Face incident')
```

### PASS · t07-anthropic-dispute (attribution, Court filings)
> Claim: Anthropic disputed the claims

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "In a statement to NPR, Anthropic spokesperson Liz Fusco said the company disagrees with the claims in the lawsuit and said "safety is central" to how it builds AI."

```python
def check(ctx):
    return ctx.require('safety', r'Anthropic spokesperson Liz Fusco said the company disagrees with the claims in the lawsuit')
```

### PASS · t08-openai-measures (attribution, Court filings)
> Claim: OpenAI affirmed its safety measures

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "OpenAI spokesperson Drew Pusateri said in a statement that the company has safety measures in place and "will continue working with state and federal leaders to ensure this technology develops safely and benefits everyone." OpenAI did not respond to NPR's questions about the former employees' statements."

```python
def check(ctx):
    return ctx.require('safety', r'OpenAI spokesperson Drew Pusateri said in a statement that the company has safety measures in place')
```

### PASS · t09-unanswered-questions (qualifier, Court filings)
> Claim: without answering questions about the former staff

Source ([primary-safety-departures-whistleblowers-metr](https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety)): "OpenAI spokesperson Drew Pusateri said in a statement that the company has safety measures in place and "will continue working with state and federal leaders to ensure this technology develops safely and benefits everyone." OpenAI did not respond to NPR's questions about the former employees' statements."

```python
def check(ctx):
    return ctx.require('safety', r'OpenAI did not respond to NPR.s questions about the former employees. statements')
```

### PASS · t11-new-license (qualifier, MITNC license)
> Claim: new MITNC-1.0 license

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "STORY: Developers launch MIT + NO CLAUDE license (MITNC-1.0) and Dump Claude campaign against Anthropic"

```python
def check(ctx):
    return ctx.require('framing', r'Developers launch MIT \+ NO CLAUDE license \(MITNC-1\.0\)')
```

### PASS · t12-excluding-anthropic (qualifier, MITNC license)
> Claim: MITNC-1.0 license excluding Anthropic

Source ([primary-mitnc-no-claude-license-backlash](https://github.com/the-shop/mitnc)): "GitHub - the-shop/mitnc: MIT + NO CLAUDE License (MITNC-1.0): MIT-style permissive terms for everyone except Anthropic, PBC · GitHub"

```python
def check(ctx):
    return ctx.require('mitnc', r'MIT \+ NO CLAUDE License \(MITNC-1\.0\): MIT-style permissive terms for everyone except Anthropic, PBC')
```

### PASS · t14-self-reported-ledger (qualifier, MITNC license)
> Claim: alongside a self-reported Dump Claude cancellation ledger

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-20/audit/sources/2026-12-20/scan-framing.txt)): "framing (Dump Claude): Advocacy campaign site; its self-reported cancellation ledger cannot independently verify identity, billing, or cancellations."

```python
def check(ctx):
    return ctx.require('framing', r'framing \(Dump Claude\): Advocacy campaign site; its self-reported cancellation ledger')
```

### PASS · t15-maintainers-classification (attribution, MITNC license)
> Claim: maintainers note the license is source-available rather than OSI-approved open source

Source ([primary-mitnc-no-claude-license-backlash](https://github.com/the-shop/mitnc)): "Source-available, not OSI Open Source or FSF Free Software: Because the Open Source Definition forbids restrictions targeting specific persons or organizations (OSD §5), MITNC-1.0 is a source-available license derived from MIT."

```python
def check(ctx):
    return ctx.require('mitnc', r'Source-available, not OSI Open Source or FSF Free Software')
```

### PASS · t16-not-osi (comparison, MITNC license)
> Claim: source-available rather than OSI-approved open source

Source ([primary-mitnc-no-claude-license-backlash](https://github.com/the-shop/mitnc)): "Source-available, not OSI Open Source or FSF Free Software: Because the Open Source Definition forbids restrictions targeting specific persons or organizations (OSD §5), MITNC-1.0 is a source-available license derived from MIT."

```python
def check(ctx):
    return ctx.require('mitnc', r'Source-available, not OSI Open Source')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://github.com/the-shop/mitnc, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
