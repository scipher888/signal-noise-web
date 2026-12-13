# Executable audit, Daily State of AI 2026-12-13

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 65 | 13 | 30 | 0 |
| takeaways | 22 | 7 | 3 | 0 |

## Sources
- `primary-openai-math-github-proofs`: [OpenAI claims a proof of Schanuel's conjecture [pdf] — Hacker News discussion (120 pts, 77 comments)](https://news.ycombinator.com/item?id=50869920) (sha256 91ad4ea4604d…)
- `x-luminabench`: [X post by @LuminaBench (Lumina)](https://x.com/LuminaBench/status/2131805168446349472) (sha256 659fe4515665…)
- `x-harshit_io777`: [X post by @Harshit_io777 (Harshit)](https://x.com/Harshit_io777/status/2131810967055151110) (sha256 261244bce8d0…)
- `x-app0zai`: [X post by @App0zai (Appozai)](https://x.com/App0zai/status/2131841391533957497) (sha256 f5682b8e4508…)
- `primary-open-weights-trace-act-local-ai`: [A 1.1-trillion-parameter AI on a $499 laptop, completely offline](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/) (sha256 48053e853ee4…)
- `x-gladstein`: [X post by @gladstein (Alex Gladstein 🌋 ⚡)](https://x.com/gladstein/status/2131871279842255286) (sha256 c458dc8808c4…)
- `x-benjaminnorton`: [X post by @BenjaminNorton (Ben Norton)](https://x.com/BenjaminNorton/status/2131913947045573096) (sha256 692f9f70907d…)
- `x-natolambert`: [X post by @natolambert (Nathan Lambert)](https://x.com/natolambert/status/2131822602456834290) (sha256 5ea2e77f83f6…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt) (sha256 cfd70050db39…)
- `primary-openai-math-github`: [openai/math repository](https://github.com/openai/math) (sha256 fa74d2b47a67…)
- `primary-hn-abc-conjecture`: [The abc conjecture [pdf] — Hacker News discussion (576 pts, 534 comments)](https://news.ycombinator.com/item?id=50867875) (sha256 f28b26e4ad01…)
- `primary-impidev-trace-act`: [Anthropic CEO Dario Amodei wants to destroy open LLMs through the TRACE Act.](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants) (sha256 6bcb8d9ce265…)

## episode

### FAIL · e30-minor-errors (qualifier, AI math manuscripts)
> Claim: minor Lean comparator errors

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "These failures appear to be trivial/irrelevant and could easily be fixed by OpenAI"

Note: The source tentatively assesses severity; the artifact states it as settled.

```python
def check(ctx):
    q = ctx.find('hn', r'These failures appear to be trivial/irrelevant and could easily be fixed by OpenAI')
    if q:
        return ctx.fail('hn', q, 'The source tentatively assesses severity; the artifact states it as settled.')
    return ctx.need('hn', None, 'Need a severity assessment.')
```

### FAIL · e53-derivative-scope (qualifier, TRACE Act)
> Claim: sweeping in fine-tunes, distillations, and quantizations of ecosystems like Qwen, DeepSeek, and Kimi

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): "The exact sweep awaits thresholds and designations, but ordinary Chinese models used for lawful work can qualify."

Note: The derivative categories are named, but coverage of the cited ecosystems is conditional.

```python
def check(ctx):
    q = ctx.find('impidev', r'The exact sweep awaits thresholds and designations, but ordinary Chinese models used for lawful work can qualify')
    if q:
        return ctx.fail('impidev', q, 'The derivative categories are named, but coverage of the cited ecosystems is conditional.')
    return ctx.need('impidev', None, 'Need the designation and threshold rules.')
```

### FAIL · e61-donation-amount (number, TRACE Act)
> Claim: forty-five thousand seven hundred fifty dollars

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): "Donors reporting Anthropic as their employer gave their principal campaign committees at least $45,750 during the 2025-2026 election cycle."

Note: The reported amount is a lower bound, not an exact total.

```python
def check(ctx):
    q = ctx.find('impidev', r'gave their principal campaign committees at least \$45,750')
    if q:
        return ctx.fail('impidev', q, 'The reported amount is a lower bound, not an exact total.')
    return ctx.need('impidev', None, 'Need the quantified donation tally.')
```

### FAIL · e66-weight-restrictions (attribution, TRACE Act)
> Claim: Anthropic's policy chief previously urged Moolenaar's committee to restrict model weights

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): ""implement appropriate export restrictions on certain model weights.""

Note: The testimony called for export restrictions on certain weights, not unrestricted-in-scope controls on weights.

```python
def check(ctx):
    q = ctx.find('impidev', r'implement appropriate export restrictions on certain model weights')
    if q:
        return ctx.fail('impidev', q, 'The testimony called for export restrictions on certain weights, not unrestricted-in-scope controls on weights.')
    return ctx.need('impidev', None, 'Need the testimony and its scope.')
```

### FAIL · e69-closed-apis (attribution, TRACE Act)
> Claim: critics argue registration rules would push developers toward closed APIs

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): "Additional friction around Qwen, DeepSeek, Kimi and their derivatives could make proprietary hosted services more attractive to some users."

Note: Artem suggests a possibility for some users, not a certain shift by developers; the source does not establish plural critics.

```python
def check(ctx):
    q = ctx.find('impidev', r'Additional friction around Qwen, DeepSeek, Kimi and their derivatives could make proprietary hosted services more attractive to some users')
    if q:
        return ctx.fail('impidev', q, 'Artem suggests a possibility for some users, not a certain shift by developers; the source does not establish plural critics.')
    return ctx.need('impidev', None, 'Need the attributed criticism.')
```

### FAIL · e88-power-draw (number, Offline Ergo)
> Claim: while drawing forty-four watts

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "Under full load this laptop draws about 44 watts of electricity."

Note: The brief gives an approximate full-load draw, not an exact measurement during that particular run.

```python
def check(ctx):
    q = ctx.find('open', r'Under full load this laptop draws about 44 watts of electricity')
    if q:
        return ctx.fail('open', q, 'The brief gives an approximate full-load draw, not an exact measurement during that particular run.')
    return ctx.need('open', None, 'Need run-specific power measurements.')
```

### FAIL · oe05-math-peer-review (objection, AI math manuscripts)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (OpenAI (GitHub)): Self-published raw research manuscripts and partial Lean formalizations from an unnamed internal OpenAI model; not peer-reviewed or independently verified by the mathematics community."

Note: Explicitly disclose the lack of peer review.

```python
def check(ctx):
    q = ctx.find('framing', r'not peer-reviewed or independently verified')
    if not ctx.art_has(r'not (?:yet )?peer[- ]reviewed|before peer review|without peer review|\bunreviewed (?:preprints|manuscripts)\b'):
        return ctx.fail('framing', q, 'Explicitly disclose the lack of peer review.')
    return ctx.ok('framing', q)
```

### FAIL · oe06-math-independent-verification (objection, AI math manuscripts)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (OpenAI (GitHub)): Self-published raw research manuscripts and partial Lean formalizations from an unnamed internal OpenAI model; not peer-reviewed or independently verified by the mathematics community."

Note: Disclose the lack of independent verification.

```python
def check(ctx):
    q = ctx.find('framing', r'not peer-reviewed or independently verified')
    if not ctx.art_has(r'(?:not (?:yet )?|nor )independently verified|not peer[- ]reviewed or independently verified|(?:await|pending)[^.!?]*independent verification|no independent verification'):
        return ctx.fail('framing', q, 'Disclose the lack of independent verification.')
    return ctx.ok('framing', q)
```

### FAIL · oe07-math-community-comments (objection, AI math manuscripts)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (Hacker News): Public developer and mathematics community discussion thread; individual comments reflect unverified participant assessments."

Note: Distinguish community comments from verified assessments or peer review.

```python
def check(ctx):
    q = ctx.find('framing', r'individual comments reflect unverified participant assessments')
    if not ctx.art_has(r'(?:Hacker News|community|participant)[^.!?]*(?:unverified|not independently verified|not peer review|not peer[- ]reviewed)|unverified (?:community|participant|Hacker News)'):
        return ctx.fail('framing', q, 'Distinguish community comments from verified assessments or peer review.')
    return ctx.ok('framing', q)
```

### FAIL · oe09-trace-contested-motives (objection, TRACE Act)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (Artem (Substack)): Author-reported investigative analysis citing FEC campaign filings, Hugging Face reports, and the Dec 9 TRACE Act draft; policy motives remain contested commentary."

Note: Make clear that the filings do not establish the bill’s motives.

```python
def check(ctx):
    q = ctx.find('framing', r'policy motives remain contested commentary')
    if not ctx.art_has(r'(?:motive[s]?|intent)[^.!?]*(?:contested|disputed|unclear|unproven|not established)|(?:donations|filings)[^.!?]*(?:do not|don.t) (?:prove|establish)[^.!?]*(?:motive|intent|influence)'):
        return ctx.fail('framing', q, 'Make clear that the filings do not establish the bill’s motives.')
    return ctx.ok('framing', q)
```

### FAIL · oe10-ergo-author-reported (objection, Offline Ergo)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (The Burritt Center): Author-reported engineering brief using a proprietary streaming inference engine; measured locally on consumer hardware, not independently replicated."

Note: Identify the benchmark as developer-reported.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported engineering brief')
    if not ctx.art_has(r'Rheingans (?:reports|reported|says|said)|according to Rheingans|(?:author|developer|company|self)[- ]reported[^.!?]*(?:run|demo|measurements|benchmark)|(?:his|Rheingans.s|Burritt Center.s) engineering brief'):
        return ctx.fail('framing', q, 'Identify the benchmark as developer-reported.')
    return ctx.ok('framing', q)
```

### FAIL · oe11-ergo-proprietary-engine (objection, Offline Ergo)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (The Burritt Center): Author-reported engineering brief using a proprietary streaming inference engine; measured locally on consumer hardware, not independently replicated."

Note: Disclose that the streaming engine is proprietary.

```python
def check(ctx):
    q = ctx.find('framing', r'proprietary streaming inference engine')
    if not ctx.art_has(r'proprietary (?:streaming |inference |multi[- ]drive )*engine'):
        return ctx.fail('framing', q, 'Disclose that the streaming engine is proprietary.')
    return ctx.ok('framing', q)
```

### FAIL · oe13-ergo-replication (objection, Offline Ergo)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (The Burritt Center): Author-reported engineering brief using a proprietary streaming inference engine; measured locally on consumer hardware, not independently replicated."

Note: Disclose that the demo has not been independently replicated.

```python
def check(ctx):
    q = ctx.find('framing', r'not independently replicated')
    if not ctx.art_has(r'not (?:yet )?independently replicated|no independent replication|awaits independent replication'):
        return ctx.fail('framing', q, 'Disclose that the demo has not been independently replicated.')
    return ctx.ok('framing', q)
```

### NEEDS-HUMAN · e02-weekend (qualifier, AI math manuscripts)
> Claim: this weekend

Source ([primary-openai-math-github-proofs](https://news.ycombinator.com/item?id=50869920)): "Interesting how OpenAI is DDoS-ing everyone with math proofs on a Saturday."

Note: The comment dates a drop, not necessarily the release of the entire 748-manuscript catalogue.

```python
def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'OpenAI is DDoS-ing everyone with math proofs on a Saturday'), 'The comment dates a drop, not necessarily the release of the entire 748-manuscript catalogue.')
```

### NEEDS-HUMAN · e03-human-byline (qualifier, AI math manuscripts)
> Claim: without a human author listed

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "The author is OpenAI."

Note: Inspect manuscript bylines across the collection; institutional credit in one thread does not establish every byline.

```python
def check(ctx):
    return ctx.need('hn', ctx.find('hn', r'The author is OpenAI'), 'Inspect manuscript bylines across the collection; institutional credit in one thread does not establish every byline.')
```

### NEEDS-HUMAN · e04-days-after (comparison, TRACE Act)
> Claim: just days after lawmakers proposed user registries for public model hubs

Source ([x-app0zai](https://x.com/App0zai/status/2131841391533957497)): "- OpenAI (Dec 12): generalises Stepanov's method and Bombieri's finite-field curve proof to number fields, replacing a single Vandermonde determinant with placed tensors, geometric tensor functionals, and Dwork's splitting function"

Note: The Dec 9 bill announcement and Dec 12 proof drop are three days apart, but the date of the entire catalogue release needs confirmation.

```python
def check(ctx):
    return ctx.need('app0zai', ctx.find('app0zai', r'OpenAI \(Dec 12\)'), 'The Dec 9 bill announcement and Dec 12 proof drop are three days apart, but the date of the entire catalogue release needs confirmation.')
```

### NEEDS-HUMAN · e06-core-question (opinion, AI governance)
> Claim: the core question is whether our rules for verifying, crediting, and gating AI still work

Note: Editorial framing.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial framing.')
```

### NEEDS-HUMAN · e07-edition-date (qualifier, Daily State of AI)
> Claim: Daily State of AI for Sunday, December 13th, 2026

Note: The scan path suggests the date but does not establish the episode title and weekday.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'/2026-12-13/'), 'The scan path suggests the date but does not establish the episode title and weekday.')
```

### NEEDS-HUMAN · e13-four-proof-claims (attribution, AI math manuscripts)
> Claim: the release claims proofs of the Extended Riemann Hypothesis, the abc conjecture, Vojta's conjecture, and Schanuel's conjecture on numbers like pi and e

Note: no source sentence matches /Schanuel.s conjecture.*(?:π|\bpi\b).*\be\b/. The list alone does not establish how the release connects Schanuel to pi and e.

```python
def check(ctx):
    return ctx.require('luminabench', r'The drop covers the Extended Riemann Hypothesis.*alongside the abc conjecture, Vojta.s conjecture, and Schanuel.s conjecture', r'Schanuel.s conjecture.*(?:π|\bpi\b).*\be\b', note='The list alone does not establish how the release connects Schanuel to pi and e.')
```

### NEEDS-HUMAN · e15-public-race (opinion, AI math manuscripts)
> Claim: The timing sharpens a public race with Anthropic

Note: Interpretation of competition.

```python
def check(ctx):
    return ctx.need(None, None, 'Interpretation of competition.')
```

### NEEDS-HUMAN · e16-alpoge-announcement (attribution, AI math manuscripts)
> Claim: On December 7th, Anthropic researcher Levent Alpoge announced that he and a colleague had used Claude to solve several of the same conjectures

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "> N.B. on December 7, 2026, Levent Alpöge announced that he and a colleague had used Claude to obtain results on several of the problems treated here (family 383 and family 384) by sharing their formal problem statements in Lean."

Note: Verify that the original announcement claimed solutions, not just results, and confirm the affiliation.

```python
def check(ctx):
    q = ctx.find('hn', r'on December 7, 2026, Levent Alpöge announced that he and a colleague had used Claude to obtain results on several of the problems treated here')
    return ctx.need('hn', q, 'Verify that the original announcement claimed solutions, not just results, and confirm the affiliation.')
```

### NEEDS-HUMAN · e22-sole-credit (attribution, AI math manuscripts)
> Claim: attributing the work solely to OpenAI

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "The author is OpenAI."

Note: A participant describes the byline; confirm sole credited authorship in the released manuscripts.

```python
def check(ctx):
    return ctx.need('hn', ctx.find('hn', r'The author is OpenAI'), 'A participant describes the byline; confirm sole credited authorship in the released manuscripts.')
```

### NEEDS-HUMAN · e23-two-fractures (opinion, AI math manuscripts)
> Claim: That openness exposes two real fractures in automated research

Note: Editorial interpretation.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial interpretation.')
```

### NEEDS-HUMAN · e24-certainty-headlines (comparison, AI math manuscripts)
> Claim: formal certainty lags behind the headlines

Source ([primary-openai-math-github](https://github.com/openai/math)): "This collection includes results at different stages of verification."

Note: Assessing the gap requires comparing specific headlines with verification status.

```python
def check(ctx):
    return ctx.need('openai2', ctx.find('openai2', r'This collection includes results at different stages of verification'), 'Assessing the gap requires comparing specific headlines with verification status.')
```

### NEEDS-HUMAN · e28-early-results (comparison, AI math manuscripts)
> Claim: On early community checks, Schanuel's conjecture is holding up, while abc and Vojta tripped minor Lean comparator errors

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "> abc and vojta both fail v4.36.0 lake comparator see abc and vojta for details."

Note: The Schanuel assessment is preliminary and the severity of the comparator failures is tentative: Lean verification results at https://math.mit.edu/~drew/schanuel/ (looking good so far) These failures appear to be trivial/irrelevant and could easily be fixed by OpenAI

```python
def check(ctx):
    q = ctx.find('openai', r'Lean verification results at .*schanuel/ \(looking good so far\)')
    r = ctx.find('hn', r'abc and vojta both fail v4\.36\.0 lake comparator')
    s = ctx.find('hn', r'These failures appear to be trivial/irrelevant')
    return ctx.need('hn', r, 'The Schanuel assessment is preliminary and the severity of the comparator failures is tentative: ' + ' '.join(x for x in (q, s) if x))
```

### NEEDS-HUMAN · e31-researcher-attribution (attribution, AI math manuscripts)
> Claim: Even when Lean compiles, researchers note a model could misstate a conjecture or exploit verifier bugs

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "It's possible and not _astronomically_ unlikely that the original question / conjecture and the Lean translation of that, are not 1:1, in which case the Lean proof answers the wrong question."

Note: The thread discusses the risks, but does not establish the attribution to researchers for both observations.

```python
def check(ctx):
    return ctx.need('hn', ctx.find('hn', r'the Lean proof answers the wrong question'), 'The thread discusses the risks, but does not establish the attribution to researchers for both observations.')
```

### NEEDS-HUMAN · e36-mathematicians-welcome (attribution, AI math manuscripts)
> Claim: Mathematicians welcomed shorter drafts such as the twenty-one-page Schanuel preprint

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "And its paper is relatively short, 21 pages."

Note: The comment establishes neither the commenter’s credentials nor a broader reception among mathematicians.

```python
def check(ctx):
    return ctx.need('hn', ctx.find('hn', r'its paper is relatively short, 21 pages'), 'The comment establishes neither the commenter’s credentials nor a broader reception among mathematicians.')
```

### NEEDS-HUMAN · e40-researcher-overlap (attribution, AI math manuscripts)
> Claim: researchers also noted key definitions overlapped with David Bryant and Paul Tupper's 2012 work on diversity theory without initial citation

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "Update: As pointed out by suddenlybananas below, OpenAI's Euclidean geometry of tensors overlaps with David Bryant and Paul Tupper work on "Diversity Theory" without proper attribution."

Note: Verify the specific definitions, initial citations, and researchers’ original statements.

```python
def check(ctx):
    return ctx.need('hn', ctx.find('hn', r'OpenAI.s Euclidean geometry of tensors overlaps with David Bryant and Paul Tupper work on .Diversity Theory. without proper attribution'), 'Verify the specific definitions, initial citations, and researchers’ original statements.')
```

### NEEDS-HUMAN · e45-many-mathematicians (attribution, AI math manuscripts)
> Claim: many mathematicians worry machine proofs settle open questions faster than humans can absorb why they are true

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "I say this as a mathematician myself with no interest at all in AI generated proofs. What's the point of a proof if nobody can understand it"

Note: One self-identified mathematician does not establish prevalence.

```python
def check(ctx):
    return ctx.need('hn', ctx.find('hn', r'I say this as a mathematician myself.*What.s the point of a proof if nobody can understand it'), 'One self-identified mathematician does not establish prevalence.')
```

### NEEDS-HUMAN · e46-understanding-pace (comparison, AI math manuscripts)
> Claim: machine proofs settle open questions faster than humans can absorb why they are true

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "In the next two years expect math to race ahead of human comprehension at the frontier."

Note: The source predicts a gap; it does not measure the claimed difference in pace.

```python
def check(ctx):
    return ctx.need('hn', ctx.find('hn', r'In the next two years expect math to race ahead of human comprehension'), 'The source predicts a gap; it does not measure the claimed difference in pace.')
```

### NEEDS-HUMAN · e58-developer-criticism (attribution, TRACE Act)
> Claim: open-weight developers question the bill's framing

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): "Describing the measure only as a response to AI hacking tools leaves that consequence out of view."

Note: Artem questions the framing; the source does not identify developers making that objection.

```python
def check(ctx):
    return ctx.need('impidev', ctx.find('impidev', r'Describing the measure only as a response to AI hacking tools leaves that consequence out of view'), 'Artem questions the framing; the source does not identify developers making that objection.')
```

### NEEDS-HUMAN · e59-filings-interpretation (opinion, TRACE Act)
> Claim: Public filings compiled by independent writer Artem highlight why open-weight developers question the bill's framing

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (Artem (Substack)): Author-reported investigative analysis citing FEC campaign filings, Hugging Face reports, and the Dec 9 TRACE Act draft; policy motives remain contested commentary."

Note: The connection between filings and the reasons for opposition is interpretive.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'policy motives remain contested commentary'), 'The connection between filings and the reasons for opposition is interpretive.')
```

### NEEDS-HUMAN · e60-donor-attribution (attribution, TRACE Act)
> Claim: Anthropic employees donated forty-five thousand seven hundred fifty dollars to Gottheimer and Moolenaar this cycle

Note: Need the recipient, employer, amount, and cycle in the source.

```python
def check(ctx):
    q = ctx.find('impidev', r'Donors reporting Anthropic as their employer gave their principal campaign committees at least \$45,750 during the 2025–2026 election cycle')
    if q:
        return ctx.fail('impidev', q, 'The source reports a lower bound, self-reported employers, and donations to committees rather than to the lawmakers personally.')
    return ctx.need('impidev', None, 'Need the recipient, employer, amount, and cycle in the source.')
```

### NEEDS-HUMAN · e62-election-cycle (qualifier, TRACE Act)
> Claim: this cycle

Note: no source sentence matches /at least \$45,750 during the 2025–2026 election cycle/. 

```python
def check(ctx):
    return ctx.require('impidev', r'at least \$45,750 during the 2025–2026 election cycle')
```

### NEEDS-HUMAN · e70-hardware-policy (opinion, Offline Ergo)
> Claim: hardware is outrunning policy gates

Note: Editorial comparison.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial comparison.')
```

### NEEDS-HUMAN · e85-air-gap-cause (attribution, Offline Ergo)
> Claim: his engine kept the run air-gapped

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "The laptop is air-gapped."

Note: The brief attributes the air gap to the laptop setup; it does not establish that the engine enforced it.

```python
def check(ctx):
    return ctx.need('open', ctx.find('open', r'The laptop is air-gapped'), 'The brief attributes the air gap to the laptop setup; it does not establish that the engine enforced it.')
```

### NEEDS-HUMAN · e89-chat-speed (opinion, Offline Ergo)
> Claim: That pace is too slow for interactive chat

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "One-page college-level explanation of photosynthesis in plain text, 596-token answer (473 words)0.109 tok/s141 s93 min"

Note: Suitability for interactive chat depends on the latency standard.

```python
def check(ctx):
    return ctx.need('open', ctx.find('open', r'One-page college-level explanation of photosynthesis.*93 min'), 'Suitability for interactive chat depends on the latency standard.')
```

### NEEDS-HUMAN · e90-privacy-tradeoff (opinion, Offline Ergo)
> Claim: for privileged legal review or off-grid use with a solar panel, keeping data in the room changes the tradeoff

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "Client facts, strategy and privileged documents, reviewed by a frontier-class model without being uploaded"

Note: The use cases are described; the value of the tradeoff is a judgment.

```python
def check(ctx):
    return ctx.need('open', ctx.find('open', r'Client facts, strategy and privileged documents, reviewed by a frontier-class\s+model without being uploaded'), 'The use cases are described; the value of the tradeoff is a judgment.')
```

### NEEDS-HUMAN · e91-regulatory-limits (opinion, AI governance)
> Claim: You cannot regulate local intelligence back inside corporate fences once trillion-parameter models fit on budget consumer hardware

Note: Policy prediction, not a result established by a hardware demonstration.

```python
def check(ctx):
    return ctx.need(None, None, 'Policy prediction, not a result established by a hardware demonstration.')
```

### NEEDS-HUMAN · e92-consumer-hardware-fit (number, Offline Ergo)
> Claim: trillion-parameter models fit on budget consumer hardware

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "The model is 36 times larger than the memory, so it can't even be loaded."

Note: One 1.1T model ran by streaming from disk. Review whether fit means can run, fits in memory, or generalizes to other models.

```python
def check(ctx):
    q = ctx.find('open', r'The model is 36 times larger than the memory, so it can.t even be loaded')
    return ctx.need('open', q, 'One 1.1T model ran by streaming from disk. Review whether fit means can run, fits in memory, or generalizes to other models.')
```

### NEEDS-HUMAN · e93-policy-priority (opinion, AI governance)
> Claim: The real work ahead is not building registration walls around public repositories, but building verification and attribution standards strong enough for a world where anyone can run frontier reasoning on a desk

Note: Normative policy recommendation with a forecast.

```python
def check(ctx):
    return ctx.need(None, None, 'Normative policy recommendation with a forecast.')
```

### NEEDS-HUMAN · e94-sunday-signoff (qualifier, Daily State of AI)
> Claim: the Daily State of AI for Sunday

Note: Need episode metadata confirming the Sunday edition.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'/2026-12-13/'), 'Need episode metadata confirming the Sunday edition.')
```

### NEEDS-HUMAN · e95-tomorrow-signoff (attribution, Daily State of AI)
> Claim: we will see you tomorrow

Note: A sign-off or promise; verify against the publication schedule if treated as factual.

```python
def check(ctx):
    return ctx.need(None, None, 'A sign-off or promise; verify against the publication schedule if treated as factual.')
```

### PASS · e01-github-count (number, AI math manuscripts)
> Claim: Seven hundred forty-eight math manuscripts landed on GitHub

Source ([primary-openai-math-github](https://github.com/openai/math)): "GitHub - openai/math · GitHub … The current catalogue contains 748 manuscripts organized into 379 families."

```python
def check(ctx):
    return ctx.require('openai2', r'GitHub - openai/math', r'The current catalogue contains 748 manuscripts')
```

### PASS · e05-proposed-registration (attribution, TRACE Act)
> Claim: lawmakers proposed user registries for public model hubs

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): "On December 9, Representatives Josh Gottheimer, a New Jersey Democrat, and John Moolenaar, a Michigan Republican, announced the TRACE Act. … Their press release presented it as a response to Chinese hackers using AI and named Hugging Face and GitHub as platforms that would have to register users of covered models and tools."

```python
def check(ctx):
    return ctx.require('impidev', r'Representatives Josh Gottheimer.*John Moolenaar.*announced the TRACE Act', r'named Hugging Face and GitHub as platforms that would have to register users of covered models and tools')
```

### PASS · e08-openai-catalogue (attribution, AI math manuscripts)
> Claim: OpenAI uploaded seven hundred forty-eight manuscripts grouped into three hundred seventy-nine families to its public GitHub repository

Source ([primary-openai-math-github](https://github.com/openai/math)): "GitHub - openai/math · GitHub … mathPublic … The current catalogue contains 748 manuscripts organized into 379 families."

```python
def check(ctx):
    return ctx.require('openai2', r'GitHub - openai/math', r'mathPublic', r'The current catalogue contains 748 manuscripts organized into 379 families')
```

### PASS · e09-manuscript-count (number, AI math manuscripts)
> Claim: seven hundred forty-eight manuscripts

Source ([primary-openai-math-github](https://github.com/openai/math)): "The current catalogue contains 748 manuscripts organized into 379 families."

```python
def check(ctx):
    return ctx.require('openai2', r'The current catalogue contains 748 manuscripts')
```

### PASS · e10-family-count (number, AI math manuscripts)
> Claim: grouped into three hundred seventy-nine families

Source ([primary-openai-math-github](https://github.com/openai/math)): "The current catalogue contains 748 manuscripts organized into 379 families."

```python
def check(ctx):
    return ctx.require('openai2', r'organized into 379 families')
```

### PASS · e11-internal-model (attribution, AI math manuscripts)
> Claim: Produced by an unreleased internal model

Source ([primary-openai-math-github](https://github.com/openai/math)): "This repository contains mathematical manuscripts and supporting proof artifacts produced by an unnamed internal OpenAI model. … The vast majority of results were obtained with the same procedure using an unreleased internal OpenAI model."

Note: The README distinguishes the model attribution from the standard procedure, which had exceptions.

```python
def check(ctx):
    return ctx.require('openai2', r'manuscripts and supporting proof artifacts produced by an unnamed internal OpenAI model', r'vast majority of results were obtained.*using an unreleased internal OpenAI model', note='The README distinguishes the model attribution from the standard procedure, which had exceptions.')
```

### PASS · e12-compute-average (number, AI math manuscripts)
> Claim: using about three hours of thinking compute per result

Source ([primary-openai-math-github](https://github.com/openai/math)): "On average, each result used three hours of ChatGPT Pro thinking compute with that model."

```python
def check(ctx):
    return ctx.require('openai2', r'On average, each result used three hours of ChatGPT Pro thinking compute with that model')
```

### PASS · e14-pi-and-e (qualifier, AI math manuscripts)
> Claim: on numbers like pi and e

Source ([x-harshit_io777](https://x.com/Harshit_io777/status/2131810967055151110)): "They just posted 12 math papers on GitHub and are claiming to have proved a stronger version of the Riemann Hypothesis, the abc conjecture, and a proof that no polynomial equation with integer coefficients can relate π and e."

```python
def check(ctx):
    return ctx.require('harshit_io777', r'claiming to have proved.*no polynomial equation with integer coefficients can relate π and e')
```

### PASS · e17-overlap (comparison, AI math manuscripts)
> Claim: several of the same conjectures

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "> N.B. on December 7, 2026, Levent Alpöge announced that he and a colleague had used Claude to obtain results on several of the problems treated here (family 383 and family 384) by sharing their formal problem statements in Lean."

```python
def check(ctx):
    return ctx.require('hn', r'used Claude to obtain results on several of the problems treated here \(family 383 and family 384\)')
```

### PASS · e18-lean-statements (attribution, AI math manuscripts)
> Claim: sharing formal Lean problem statements without releasing the proofs

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "> N.B. on December 7, 2026, Levent Alpöge announced that he and a colleague had used Claude to obtain results on several of the problems treated here (family 383 and family 384) by sharing their formal problem statements in Lean."

Note: The external account separately says the announcement did not include proofs: 5 days ago an Anthropic researcher announced Claude had solved those problems, but only released the problem statements without the actual proofs.

```python
def check(ctx):
    q = ctx.find('hn', r'Levent Alpöge announced.*sharing their formal problem statements in Lean')
    r = ctx.find('luminabench', r'an Anthropic researcher announced Claude had solved those problems, but only released the problem statements without the actual proofs')
    if q and r:
        return ctx.ok('hn', q, 'The external account separately says the announcement did not include proofs: ' + r)
    return ctx.need('hn', q, 'Need both the Lean format and the no-proofs qualification.')
```

### PASS · e19-no-proofs (qualifier, AI math manuscripts)
> Claim: without releasing the proofs

Source ([x-luminabench](https://x.com/LuminaBench/status/2131805168446349472)): "5 days ago an Anthropic researcher announced Claude had solved those problems, but only released the problem statements without the actual proofs."

```python
def check(ctx):
    return ctx.require('luminabench', r'an Anthropic researcher announced Claude had solved those problems, but only released the problem statements without the actual proofs')
```

### PASS · e20-five-days (number, AI math manuscripts)
> Claim: Five days later

Source ([x-luminabench](https://x.com/LuminaBench/status/2131805168446349472)): "5 days ago an Anthropic researcher announced Claude had solved those problems, but only released the problem statements without the actual proofs."

```python
def check(ctx):
    return ctx.require('luminabench', r'5 days ago an Anthropic researcher announced Claude had solved those problems')
```

### PASS · e21-open-files (attribution, AI math manuscripts)
> Claim: OpenAI published its own manuscripts and Lean files openly

Source ([x-luminabench](https://x.com/LuminaBench/status/2131805168446349472)): "@LuminaBench: 🚨 BREAKING: OpenAI just silently dropped full proofs and Lean 4 files for the Riemann Hypothesis and the abc conjecture publicly on GitHub … OpenAI just uploaded all 12 full manuscripts and over 260 Lean 4 proof files in one commit"

```python
def check(ctx):
    return ctx.require('luminabench', r'OpenAI just silently dropped full proofs and Lean 4 files.*publicly on GitHub', r'OpenAI just uploaded all 12 full manuscripts')
```

### PASS · e25-formalization-share (number, AI math manuscripts)
> Claim: Only about forty-two percent of OpenAI's top-line results carry Lean formalizations

Source ([primary-openai-math-github](https://github.com/openai/math)): "The Lean library and formalization catalogue describe the available formal proofs, their associated papers, and verification configurations. … The repository has ~42% top-line results formalized."

```python
def check(ctx):
    return ctx.require('openai2', r'The Lean library and formalization catalogue describe the available formal proofs', r'The repository has ~42% top-line results formalized')
```

### PASS · e26-openai-raw-label (attribution, AI math manuscripts)
> Claim: OpenAI labels the collection raw research data rather than polished papers

Source ([primary-openai-math-github](https://github.com/openai/math)): "In our view, these manuscripts are best understood as a form of raw research data, rather than polished academic papers."

```python
def check(ctx):
    return ctx.require('openai2', r'In our view, these manuscripts are best understood as a form of raw research data, rather than polished academic papers')
```

### PASS · e27-raw-versus-polished (comparison, AI math manuscripts)
> Claim: raw research data rather than polished papers

Source ([primary-openai-math-github](https://github.com/openai/math)): "In our view, these manuscripts are best understood as a form of raw research data, rather than polished academic papers."

```python
def check(ctx):
    return ctx.require('openai2', r'raw research data, rather than polished academic papers')
```

### PASS · e29-community-checks (qualifier, AI math manuscripts)
> Claim: On early community checks

Source ([primary-openai-math-github-proofs](https://news.ycombinator.com/item?id=50869920)): "Lean verification results at https://math.mit.edu/~drew/schanuel/ (looking good so far)"

```python
def check(ctx):
    return ctx.require('openai', r'Lean verification results at .*schanuel/ \(looking good so far\)')
```

### PASS · e32-compilation (qualifier, AI math manuscripts)
> Claim: Even when Lean compiles

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "Part of it is that someone has to formally verify that the lean proof reflects what you set out to prove (like just because a program compiles, it may not do exactly want we wanted) , and another part of it is that the generated paper is usually written like a mad man on psychedelics."

```python
def check(ctx):
    return ctx.require('hn', r'verify that the lean proof reflects what you set out to prove.*just because a program compiles')
```

### PASS · e33-checker-motivation (attribution, AI math manuscripts)
> Claim: driving interest in formally verified checkers like con-leche

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "He's also talking about the main Lean project, which had soundness bugs in the past, providing the motivation to develop a proven-correct proof checker in the first place. … It's data but it's also data before con-leche, the formally verified lean 4 kernel, started shipping in October."

```python
def check(ctx):
    return ctx.require('hn', r'soundness bugs in the past, providing the motivation to develop a proven-correct proof checker', r'con-leche, the formally verified lean 4 kernel')
```

### PASS · e34-tensor-geometry (attribution, AI math manuscripts)
> Claim: OpenAI's papers rely on Euclidean and arithmetic tensor geometry

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "Most of the papers therein assert that their "arithmetic tensor geometry, developed with AI" (quote from the papers) is a key proof-ingredient. … Moreover, arithmetic tensor geometry seems to the number-theoretic incarnation of the Euclidean tensor geometry developed in their November 24 paper-drop, where they also applied their theory to prove conjectures in complexity theory and combinatorics."

Note: Participant assessment of the relationship, not independent verification.

```python
def check(ctx):
    return ctx.require('hn', r'Most of the papers therein assert that their .*arithmetic tensor geometry.*is a key proof-ingredient', r'arithmetic tensor geometry seems to the number-theoretic incarnation of the Euclidean tensor geometry', note='Participant assessment of the relationship, not independent verification.')
```

### PASS · e35-strassen-link (attribution, AI math manuscripts)
> Claim: extending Volker Strassen's work on tensors to link complexity theory with number theory

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "This is not alien math conjured rom Platonica, it builds on Strassen's asymptotic spectrum of tensors and an idea in diversity theory, something that Bryant and Tupper had already studied by 2012, called mean-width diversity. … It's alien because GPT has, left to its own devices, found new tools that are seemingly so powerful that they can be applied to complexity theory and number theory alike."

Note: Both are participant assessments.

```python
def check(ctx):
    return ctx.require('hn', r'builds on Strassen.s asymptotic spectrum of tensors', r'new tools that are seemingly so powerful that they can be applied to complexity theory and number theory alike', note='Both are participant assessments.')
```

### PASS · e37-schanuel-pages (number, AI math manuscripts)
> Claim: twenty-one-page Schanuel preprint

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "And its paper is relatively short, 21 pages. … https://github.com/openai/math/blob/main/preprints/Schanuels..."

```python
def check(ctx):
    return ctx.require('hn', r'its paper is relatively short, 21 pages', r'github\.com/openai/math/blob/main/preprints/Schanuels')
```

### PASS · e38-draft-length-comparison (comparison, AI math manuscripts)
> Claim: shorter drafts such as the twenty-one-page Schanuel preprint compared with earlier multimillion-line Lean dumps

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "And its paper is relatively short, 21 pages. … https://github.com/openai/math/blob/main/preprints/Schanuels... … After RH coming out to 17m lines of lean, I looked into this to understand the distribution of proof lengths."

Note: These are different formats, not a like-for-like proof length comparison.

```python
def check(ctx):
    return ctx.require('hn', r'its paper is relatively short, 21 pages', r'github\.com/openai/math/blob/main/preprints/Schanuels', r'After RH coming out to 17m lines of lean', note='These are different formats, not a like-for-like proof length comparison.')
```

### PASS · e39-multimillion-lines (number, AI math manuscripts)
> Claim: earlier multimillion-line Lean dumps

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "The alien thing is multimillion-line piles of Lean being dumped by the other guys."

```python
def check(ctx):
    return ctx.require('hn', r'The alien thing is multimillion-line piles of Lean being dumped by the other guys')
```

### PASS · e41-definition-overlap (comparison, AI math manuscripts)
> Claim: key definitions overlapped with David Bryant and Paul Tupper's 2012 work on diversity theory

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "This is not alien math conjured rom Platonica, it builds on Strassen's asymptotic spectrum of tensors and an idea in diversity theory, something that Bryant and Tupper had already studied by 2012, called mean-width diversity. … Its central definition is a very simple special case of the tensor geometry stuff, not useful for solving any of the crazy hard problems we are talking about."

Note: Unverified participant assessments.

```python
def check(ctx):
    return ctx.require('hn', r'an idea in diversity theory, something that Bryant and Tupper had already studied by 2012, called mean-width diversity', r'Its central definition is a very simple special case of the tensor geometry stuff', note='Unverified participant assessments.')
```

### PASS · e42-diversity-credit (attribution, AI math manuscripts)
> Claim: David Bryant and Paul Tupper's 2012 work on diversity theory

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "Update: As pointed out by suddenlybananas below, OpenAI's Euclidean geometry of tensors overlaps with David Bryant and Paul Tupper work on "Diversity Theory" without proper attribution. … This is not alien math conjured rom Platonica, it builds on Strassen's asymptotic spectrum of tensors and an idea in diversity theory, something that Bryant and Tupper had already studied by 2012, called mean-width diversity."

```python
def check(ctx):
    return ctx.require('hn', r'David Bryant and Paul Tupper work on .Diversity Theory.', r'an idea in diversity theory, something that Bryant and Tupper had already studied by 2012')
```

### PASS · e43-initial-citation (qualifier, AI math manuscripts)
> Claim: without initial citation

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "I linked to the reply, from an assistant professor of mathematics at Stanford who studied under James Maynard, saying Bryant and Tupper should be credited; when I looked into Bryant and Tupper I saw one of them recently gave a lecture titled 'Attribution Issues and AI Regurgitation' that states "the [OpenAI proof] includes several of our published results without citation" and "[it] uses the same notation as us [which] is a bit of a smoking gun". … The abc paper now acknowledges that prior work."

Note: Reported in community discussion; not a direct inspection of version history.

```python
def check(ctx):
    return ctx.require('hn', r'includes several of our published results without citation', r'The abc paper now acknowledges that prior work', note='Reported in community discussion; not a direct inspection of version history.')
```

### PASS · e44-abc-acknowledgment (attribution, AI math manuscripts)
> Claim: a prior contribution the abc paper now acknowledges

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "The abc paper now acknowledges that prior work."

```python
def check(ctx):
    return ctx.require('hn', r'The abc paper now acknowledges that prior work')
```

### PASS · e47-github-research (attribution, AI math manuscripts)
> Claim: OpenAI pushed research onto GitHub

Source ([primary-openai-math-github](https://github.com/openai/math)): "GitHub - openai/math · GitHub … This repository contains mathematical manuscripts and supporting proof artifacts produced by an unnamed internal OpenAI model."

```python
def check(ctx):
    return ctx.require('openai2', r'GitHub - openai/math', r'This repository contains mathematical manuscripts and supporting proof artifacts produced by an unnamed internal OpenAI model')
```

### PASS · e48-platform-access (qualifier, TRACE Act)
> Claim: a separate fight erupted over who can pull open weights down from platforms like it

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): "Their press release presented it as a response to Chinese hackers using AI and named Hugging Face and GitHub as platforms that would have to register users of covered models and tools. … For open-model users, the practical question is access to the models they already use for coding, research and local inference."

```python
def check(ctx):
    return ctx.require('impidev', r'named Hugging Face and GitHub as platforms that would have to register users of covered models and tools', r'For open-model users, the practical question is access to the models they already use')
```

### PASS · e49-trace-introduction (attribution, TRACE Act)
> Claim: On December 9th, Representatives Josh Gottheimer and John Moolenaar introduced the TRACE Act as a response to foreign cyberattacks

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): "On December 9, Representatives Josh Gottheimer, a New Jersey Democrat, and John Moolenaar, a Michigan Republican, announced the TRACE Act. … Their press release presented it as a response to Chinese hackers using AI and named Hugging Face and GitHub as platforms that would have to register users of covered models and tools."

Note: This supports the stated rationale, not a finding about actual motives or legislative filing.

```python
def check(ctx):
    return ctx.require('impidev', r'On December 9, Representatives Josh Gottheimer, a New Jersey Democrat, and John Moolenaar, a Michigan Republican, announced the TRACE Act', r'Their press release presented it as a response to Chinese hackers using AI', note='This supports the stated rationale, not a finding about actual motives or legislative filing.')
```

### PASS · e50-stated-rationale (qualifier, TRACE Act)
> Claim: as a response to foreign cyberattacks

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): "Their press release presented it as a response to Chinese hackers using AI and named Hugging Face and GitHub as platforms that would have to register users of covered models and tools."

Note: Stated rationale.

```python
def check(ctx):
    return ctx.require('impidev', r'Their press release presented it as a response to Chinese hackers using AI', note='Stated rationale.')
```

### PASS · e51-platform-obligation (attribution, TRACE Act)
> Claim: The draft bill would require GitHub and Hugging Face to register users of covered models tied to foreign entities of concern

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): "Their press release presented it as a response to Chinese hackers using AI and named Hugging Face and GitHub as platforms that would have to register users of covered models and tools. … The breadth starts with the imported definition of a foreign entity of concern. … Under the published draft, qualifying foundation models can enter scope through a Commerce-set parameter threshold or designation, without a hacking purpose or criminal use."

```python
def check(ctx):
    return ctx.require('impidev', r'named Hugging Face and GitHub as platforms that would have to register users of covered models and tools', r'imported definition of a foreign entity of concern', r'Under the published draft, qualifying foundation models can enter scope through a Commerce-set parameter threshold or designation')
```

### PASS · e52-foreign-entities (qualifier, TRACE Act)
> Claim: covered models tied to foreign entities of concern

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): "The breadth starts with the imported definition of a foreign entity of concern. … Quantizing a Chinese model into GGUF or fine-tuning it abroad does not by itself break that link."

```python
def check(ctx):
    return ctx.require('impidev', r'imported definition of a foreign entity of concern', r'Quantizing a Chinese model into GGUF or fine-tuning it abroad does not by itself break that link')
```

### PASS · e54-hub-attribution (attribution, TRACE Act)
> Claim: Hugging Face reports Chinese labs produce most of its top-liked open models

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): "In its November 30 report, Hugging Face says Chinese labs produce a majority of the Hub's most-liked open models and that Qwen has more than 180,000 derivatives."

```python
def check(ctx):
    return ctx.require('impidev', r'Hugging Face says Chinese labs produce a majority of the Hub.s most-liked open models')
```

### PASS · e55-top-liked-majority (qualifier, TRACE Act)
> Claim: most of its top-liked open models

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): "In its November 30 report, Hugging Face says Chinese labs produce a majority of the Hub's most-liked open models and that Qwen has more than 180,000 derivatives."

```python
def check(ctx):
    return ctx.require('impidev', r'a majority of the Hub.s most-liked open models')
```

### PASS · e56-qwen-downloads (number, TRACE Act)
> Claim: Qwen drawing nearly forty million monthly GGUF downloads

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): "Hugging Face's summer report recorded 39.6 million monthly GGUF downloads for Qwen, compared with 20.8 million for Gemma and 7.5 million for Llama."

```python
def check(ctx):
    return ctx.require('impidev', r'Hugging Face.s summer report recorded 39\.6 million monthly GGUF downloads for Qwen')
```

### PASS · e57-artem-filings (attribution, TRACE Act)
> Claim: Public filings compiled by independent writer Artem

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (Artem (Substack)): Author-reported investigative analysis citing FEC campaign filings, Hugging Face reports, and the Dec 9 TRACE Act draft; policy motives remain contested commentary."

```python
def check(ctx):
    return ctx.require('framing', r'Artem \(Substack\).*Author-reported investigative analysis citing FEC campaign filings')
```

### PASS · e63-public-first-funding (attribution, TRACE Act)
> Claim: Anthropic committed forty million dollars to the advocacy group Public First Action

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): "The institutional connection runs through Public First Action, a bipartisan advocacy organization organized as a 501(c)(4). … On February 12, 2026, Anthropic announced a $20 million contribution to the organization. … On July 21, it announced another $20 million, bringing its stated support to $40 million."

```python
def check(ctx):
    return ctx.require('impidev', r'The institutional connection runs through Public First Action, a bipartisan advocacy organization', r'Anthropic announced a \$20 million contribution to the organization', r'it announced another \$20 million, bringing its stated support to \$40 million')
```

### PASS · e64-funding-amount (number, TRACE Act)
> Claim: forty million dollars

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): "On July 21, it announced another $20 million, bringing its stated support to $40 million."

```python
def check(ctx):
    return ctx.require('impidev', r'bringing its stated support to \$40 million')
```

### PASS · e65-advertising (attribution, TRACE Act)
> Claim: Public First Action, which ran ads praising Gottheimer and slated support for Moolenaar

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): "In an April 2 report, ABC News quoted the organization's spokesperson confirming that it had run advertisements thanking him for his AI record. … In a July 17 release, Public First Action unveiled its $15 million Conservative Consensus Project. … It named Moolenaar among lawmakers whose records it planned to highlight in forthcoming advertisements."

Note: Planned promotion, not evidence of ads already run for Moolenaar or of a candidate endorsement.

```python
def check(ctx):
    return ctx.require('impidev', r'had run advertisements thanking him for his AI record', r'Public First Action unveiled its \$15 million Conservative Consensus Project', r'It named Moolenaar among lawmakers whose records it planned to highlight in forthcoming advertisements', note='Planned promotion, not evidence of ads already run for Moolenaar or of a candidate endorsement.')
```

### PASS · e67-earmark-attribution (attribution, TRACE Act)
> Claim: Anthropic says its funding was earmarked for policy education rather than candidate elections

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): "Anthropic's July announcement earmarked both donations for Public First Action's education and policy work and excluded their use to influence candidate elections."

```python
def check(ctx):
    return ctx.require('impidev', r'Anthropic.s July announcement earmarked both donations for Public First Action.s education and policy work and excluded their use to influence candidate elections')
```

### PASS · e68-earmark-comparison (comparison, TRACE Act)
> Claim: for policy education rather than candidate elections

Source ([primary-impidev-trace-act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)): "Anthropic's July announcement earmarked both donations for Public First Action's education and policy work and excluded their use to influence candidate elections."

```python
def check(ctx):
    return ctx.require('impidev', r'education and policy work and excluded their use to influence candidate elections')
```

### PASS · e71-demo-details (attribution, Offline Ergo)
> Claim: On December 10th, Wisconsin developer Ken Rheingans showed Amazon's Ergo model, with one point one trillion parameters and a six hundred twenty-two gigabyte footprint, running completely offline on a Costco laptop bought on sale for four hundred ninety-nine dollars with sixteen gigabytes of memory

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "Ken Rheingans · December 10, 2026 … I'm Ken Rheingans, the solo developer and creator of the offline AI products of The Burritt Center, LLC. … Built in Wisconsin, not Silicon Valley. … bought it new on sale at Costco for $499 on December 7, 2026: an Acer Aspire Go 15 with 16 GB of memory … Amazon's 1.1-trillion-parameter Ergo model, a 622 GB build, entirely offline on it, using the processor only."

Note: December 10 is the brief’s publication date, not necessarily the run date.

```python
def check(ctx):
    return ctx.require('open', r'Ken Rheingans · December 10, 2026', r'I.m Ken Rheingans, the solo developer', r'Built in Wisconsin', r'bought it new on sale at Costco for \$499.*an\s+Acer Aspire Go 15 with 16 GB of memory', r'Amazon.s 1\.1-trillion-parameter Ergo model, a 622 GB build, entirely offline on it', note='December 10 is the brief’s publication date, not necessarily the run date.')
```

### PASS · e72-wisconsin-developer (qualifier, Offline Ergo)
> Claim: Wisconsin developer Ken Rheingans

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "I'm Ken Rheingans, the solo developer and creator of the offline AI products of The Burritt Center, LLC. … Built in Wisconsin, not Silicon Valley."

```python
def check(ctx):
    return ctx.require('open', r'I.m Ken Rheingans, the solo developer', r'Built in Wisconsin')
```

### PASS · e73-amazon-ergo (attribution, Offline Ergo)
> Claim: Amazon's Ergo model

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "Amazon's 1.1-trillion-parameter Ergo model, a 622 GB build, entirely offline on it, using the processor only."

```python
def check(ctx):
    return ctx.require('open', r'Amazon.s 1\.1-trillion-parameter Ergo model')
```

### PASS · e74-ergo-parameters (number, Offline Ergo)
> Claim: one point one trillion parameters

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "Amazon's 1.1-trillion-parameter Ergo model, a 622 GB build, entirely offline on it, using the processor only."

```python
def check(ctx):
    return ctx.require('open', r'Amazon.s 1\.1-trillion-parameter Ergo model')
```

### PASS · e75-ergo-footprint (number, Offline Ergo)
> Claim: a six hundred twenty-two gigabyte footprint

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "Amazon's 1.1-trillion-parameter Ergo model, a 622 GB build, entirely offline on it, using the processor only."

```python
def check(ctx):
    return ctx.require('open', r'Ergo model, a 622 GB build')
```

### PASS · e76-entirely-offline (qualifier, Offline Ergo)
> Claim: running completely offline

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "ran Amazon's 1.1-trillion-parameter Ergo model, a 622 GB build, entirely offline"

```python
def check(ctx):
    return ctx.require('open', r'ran\s+Amazon.s 1\.1-trillion-parameter Ergo model, a 622 GB build, entirely offline')
```

### PASS · e77-costco-price (number, Offline Ergo)
> Claim: a Costco laptop bought on sale for four hundred ninety-nine dollars

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "I bought it new on sale at Costco for $499 on December 7, 2026: an"

```python
def check(ctx):
    return ctx.require('open', r'I bought it new on sale at Costco for \$499')
```

### PASS · e78-memory (number, Offline Ergo)
> Claim: sixteen gigabytes of memory

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "Acer Aspire Go 15 with 16 GB of memory and a four-core AMD Ryzen 5 processor."

```python
def check(ctx):
    return ctx.require('open', r'Acer Aspire Go 15 with 16 GB of memory')
```

### PASS · e79-streaming-configuration (attribution, Offline Ergo)
> Claim: streaming unmodified four-bit weights across three solid-state drives at nearly four gigabytes per second

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "four-bit (MXFP4) expert weights and no further quantization or pruning … The model is read from the drives while it runs, from three drives at once, at nearly four gigabytes a second … DrivesInternal: Micron 2500 1 TB NVMe. External: two SSK 1 TB portable SSDs"

Note: Four-bit describes the expert weights, not every weight in the model.

```python
def check(ctx):
    return ctx.require('open', r'four-bit \(MXFP4\) expert weights and no further\s+quantization or pruning', r'The model is read from the drives while it runs, from three drives at once, at\s+nearly four gigabytes a second', r'DrivesInternal: Micron 2500 1 TB NVMe\. External: two SSK 1 TB portable SSDs', note='Four-bit describes the expert weights, not every weight in the model.')
```

### PASS · e80-unmodified-weights (qualifier, Offline Ergo)
> Claim: unmodified four-bit weights

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "The model is used exactly as Amazon published it, with its four-bit (MXFP4) expert weights and no further quantization or pruning"

```python
def check(ctx):
    return ctx.require('open', r'The model is used exactly as Amazon published it, with its four-bit \(MXFP4\) expert weights and no further\s+quantization or pruning')
```

### PASS · e81-four-bit (number, Offline Ergo)
> Claim: four-bit weights

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "The model is used exactly as Amazon published it, with its four-bit (MXFP4) expert weights and no further"

Note: Applies to expert weights.

```python
def check(ctx):
    return ctx.require('open', r'four-bit \(MXFP4\) expert weights', note='Applies to expert weights.')
```

### PASS · e82-three-drives (number, Offline Ergo)
> Claim: three solid-state drives

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "DrivesInternal: Micron 2500 1 TB NVMe. External: two SSK 1 TB portable SSDs … The model is read from the drives while it runs, from three drives at once, at"

```python
def check(ctx):
    return ctx.require('open', r'DrivesInternal: Micron 2500 1 TB NVMe\. External: two SSK 1 TB portable SSDs', r'from three drives at once')
```

### PASS · e83-drive-throughput (number, Offline Ergo)
> Claim: nearly four gigabytes per second

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "from three drives at once, at nearly four gigabytes a second"

```python
def check(ctx):
    return ctx.require('open', r'from three drives at once, at\s+nearly four gigabytes a second')
```

### PASS · e84-helper-model (attribution, Offline Ergo)
> Claim: using a helper model to guess words ahead

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "A small helper model guesses the next few words"

```python
def check(ctx):
    return ctx.require('open', r'A small helper model guesses the\s+next few words')
```

### PASS · e86-photosynthesis-time (number, Offline Ergo)
> Claim: It took ninety-three minutes to write a one-page explanation of photosynthesis

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "A one-page expert answer takes about 90 minutes: a 473-word, college-level explanation of photosynthesis took 93 minutes from the question to the last word"

```python
def check(ctx):
    return ctx.require('open', r'A one-page expert answer takes about 90 minutes: a 473-word, college-level explanation of photosynthesis\s+took 93 minutes from the question to the last word')
```

### PASS · e87-photosynthesis-page (number, Offline Ergo)
> Claim: a one-page explanation of photosynthesis

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "One-page college-level explanation of photosynthesis in plain text, 596-token answer (473 words)0.109 tok/s141 s93 min"

```python
def check(ctx):
    return ctx.require('open', r'One-page college-level explanation of photosynthesis in plain text')
```

### PASS · oe01-math-company-reported (objection, AI math manuscripts)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (OpenAI (GitHub)): Self-published raw research manuscripts and partial Lean formalizations from an unnamed internal OpenAI model; not peer-reviewed or independently verified by the mathematics community."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Self-published raw research manuscripts')
    if not ctx.art_has(r'\b(?:company[- ]reported|self[- ]published|OpenAI (?:reports|claims|says|labels)|the release claims)\b'):
        return ctx.fail('framing', q, 'Identify the math claims as company-reported.')
    return ctx.ok('framing', q)
```

### PASS · oe02-math-raw-research (objection, AI math manuscripts)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (OpenAI (GitHub)): Self-published raw research manuscripts and partial Lean formalizations from an unnamed internal OpenAI model; not peer-reviewed or independently verified by the mathematics community."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Self-published raw research manuscripts')
    if not ctx.art_has(r'\braw research (?:data|manuscripts)\b'):
        return ctx.fail('framing', q, 'Describe the collection as raw research.')
    return ctx.ok('framing', q)
```

### PASS · oe03-math-partial-lean (objection, AI math manuscripts)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (OpenAI (GitHub)): Self-published raw research manuscripts and partial Lean formalizations from an unnamed internal OpenAI model; not peer-reviewed or independently verified by the mathematics community."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'partial Lean formalizations')
    if not ctx.art_has(r'partial Lean|not all[^.!?]*Lean|(?:42\s*(?:%|percent)|forty[- ]two percent)[^.!?]*Lean'):
        return ctx.fail('framing', q, 'State that Lean coverage is partial.')
    return ctx.ok('framing', q)
```

### PASS · oe04-math-internal-model (objection, AI math manuscripts)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (OpenAI (GitHub)): Self-published raw research manuscripts and partial Lean formalizations from an unnamed internal OpenAI model; not peer-reviewed or independently verified by the mathematics community."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'unnamed internal OpenAI model')
    if not ctx.art_has(r'(?:unnamed|undisclosed|unreleased) internal (?:OpenAI )?model'):
        return ctx.fail('framing', q, 'Identify the model as internal and not publicly identified or released.')
    return ctx.ok('framing', q)
```

### PASS · oe08-trace-author-reported (objection, TRACE Act)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (Artem (Substack)): Author-reported investigative analysis citing FEC campaign filings, Hugging Face reports, and the Dec 9 TRACE Act draft; policy motives remain contested commentary."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported investigative analysis citing FEC campaign filings')
    if not ctx.art_has(r'(?:according to|compiled by|analysis by|reported by) (?:independent writer )?Artem|Artem.s (?:analysis|report|tally)'):
        return ctx.fail('framing', q, 'Attribute the investigation and filing-based tally to Artem.')
    return ctx.ok('framing', q)
```

### PASS · oe12-ergo-local-measurement (objection, Offline Ergo)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (The Burritt Center): Author-reported engineering brief using a proprietary streaming inference engine; measured locally on consumer hardware, not independently replicated."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'measured locally on consumer hardware')
    if not ctx.art_has(r'(?:ran|running|run)[^.!?]*offline[^.!?]*(?:Costco|consumer|laptop)|(?:measured|tested|benchmarked)[^.!?]*(?:Costco|consumer|laptop)'):
        return ctx.fail('framing', q, 'Tie the reported measurements to the local consumer-hardware demo.')
    return ctx.ok('framing', q)
```

## takeaways

### FAIL · ot04-math-internal-model (objection, OpenAI math manuscripts)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (OpenAI (GitHub)): Self-published raw research manuscripts and partial Lean formalizations from an unnamed internal OpenAI model; not peer-reviewed or independently verified by the mathematics community."

Note: Identify the model as internal and not publicly identified or released.

```python
def check(ctx):
    q = ctx.find('framing', r'unnamed internal OpenAI model')
    if not ctx.art_has(r'(?:unnamed|undisclosed|unreleased) internal (?:OpenAI )?model'):
        return ctx.fail('framing', q, 'Identify the model as internal and not publicly identified or released.')
    return ctx.ok('framing', q)
```

### FAIL · ot05-math-peer-review (objection, OpenAI math manuscripts)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (OpenAI (GitHub)): Self-published raw research manuscripts and partial Lean formalizations from an unnamed internal OpenAI model; not peer-reviewed or independently verified by the mathematics community."

Note: Explicitly disclose the lack of peer review.

```python
def check(ctx):
    q = ctx.find('framing', r'not peer-reviewed or independently verified')
    if not ctx.art_has(r'not (?:yet )?peer[- ]reviewed|before peer review|without peer review|\bunreviewed (?:preprints|manuscripts)\b'):
        return ctx.fail('framing', q, 'Explicitly disclose the lack of peer review.')
    return ctx.ok('framing', q)
```

### FAIL · ot06-math-independent-verification (objection, OpenAI math manuscripts)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (OpenAI (GitHub)): Self-published raw research manuscripts and partial Lean formalizations from an unnamed internal OpenAI model; not peer-reviewed or independently verified by the mathematics community."

Note: Disclose the lack of independent verification.

```python
def check(ctx):
    q = ctx.find('framing', r'not peer-reviewed or independently verified')
    if not ctx.art_has(r'(?:not (?:yet )?|nor )independently verified|not peer[- ]reviewed or independently verified|(?:await|pending)[^.!?]*independent verification|no independent verification'):
        return ctx.fail('framing', q, 'Disclose the lack of independent verification.')
    return ctx.ok('framing', q)
```

### FAIL · ot07-ergo-author-reported (objection, Offline Ergo demo)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (The Burritt Center): Author-reported engineering brief using a proprietary streaming inference engine; measured locally on consumer hardware, not independently replicated."

Note: Identify the benchmark as developer-reported.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported engineering brief')
    if not ctx.art_has(r'Rheingans (?:reports|reported|says|said)|according to Rheingans|(?:author|developer|company|self)[- ]reported[^.!?]*(?:run|demo|measurements|benchmark)|(?:his|Rheingans.s|Burritt Center.s) engineering brief'):
        return ctx.fail('framing', q, 'Identify the benchmark as developer-reported.')
    return ctx.ok('framing', q)
```

### FAIL · ot08-ergo-proprietary-engine (objection, Offline Ergo demo)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (The Burritt Center): Author-reported engineering brief using a proprietary streaming inference engine; measured locally on consumer hardware, not independently replicated."

Note: Disclose that the streaming engine is proprietary.

```python
def check(ctx):
    q = ctx.find('framing', r'proprietary streaming inference engine')
    if not ctx.art_has(r'proprietary (?:streaming |inference |multi[- ]drive )*engine'):
        return ctx.fail('framing', q, 'Disclose that the streaming engine is proprietary.')
    return ctx.ok('framing', q)
```

### FAIL · ot10-ergo-replication (objection, Offline Ergo demo)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (The Burritt Center): Author-reported engineering brief using a proprietary streaming inference engine; measured locally on consumer hardware, not independently replicated."

Note: Disclose that the demo has not been independently replicated.

```python
def check(ctx):
    q = ctx.find('framing', r'not independently replicated')
    if not ctx.art_has(r'not (?:yet )?independently replicated|no independent replication|awaits independent replication'):
        return ctx.fail('framing', q, 'Disclose that the demo has not been independently replicated.')
    return ctx.ok('framing', q)
```

### FAIL · t03-unauthored (qualifier, OpenAI math manuscripts)
> Claim: unauthored math manuscripts

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "The author is OpenAI."

Note: Unauthored is stronger than no individual human byline; the discussion identifies an institutional author.

```python
def check(ctx):
    q = ctx.find('hn', r'The author is OpenAI')
    if q:
        return ctx.fail('hn', q, 'Unauthored is stronger than no individual human byline; the discussion identifies an institutional author.')
    return ctx.need('hn', None, 'Check the manuscript bylines.')
```

### NEEDS-HUMAN · t01-upload-and-authorship (attribution, OpenAI math manuscripts)
> Claim: OpenAI uploaded 748 unauthored math manuscripts

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "The author is OpenAI."

Note: The repository confirms 748 manuscripts; check institutional bylines before calling them unauthored.

```python
def check(ctx):
    return ctx.need('hn', ctx.find('hn', r'The author is OpenAI'), 'The repository confirms 748 manuscripts; check institutional bylines before calling them unauthored.')
```

### NEEDS-HUMAN · t02-count-and-authorship (number, OpenAI math manuscripts)
> Claim: 748 unauthored math manuscripts

Source ([primary-openai-math-github](https://github.com/openai/math)): "The current catalogue contains 748 manuscripts organized into 379 families."

Note: The count matches, but this sentence does not establish that the counted manuscripts were unauthored.

```python
def check(ctx):
    q = ctx.find('openai2', r'The current catalogue contains 748 manuscripts organized into 379 families')
    return ctx.need('openai2', q, 'The count matches, but this sentence does not establish that the counted manuscripts were unauthored.')
```

### NEEDS-HUMAN · t05-major-conjectures (qualifier, OpenAI math manuscripts)
> Claim: major conjectures

Source ([primary-hn-abc-conjecture](https://news.ycombinator.com/item?id=50867875)): "Schanuel and Vojta are hard."

Note: Major is a qualitative assessment.

```python
def check(ctx):
    return ctx.need('hn', ctx.find('hn', r'Schanuel and Vojta are hard'), 'Major is a qualitative assessment.')
```

### PASS · ot01-math-company-reported (objection, OpenAI math manuscripts)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (OpenAI (GitHub)): Self-published raw research manuscripts and partial Lean formalizations from an unnamed internal OpenAI model; not peer-reviewed or independently verified by the mathematics community."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Self-published raw research manuscripts')
    if not ctx.art_has(r'company[- ]reported|self[- ]published|OpenAI[^.!?]*(?:claiming proofs|claims|reports|calls them raw research data)'):
        return ctx.fail('framing', q, 'Identify the math claims as company-reported.')
    return ctx.ok('framing', q)
```

### PASS · ot02-math-raw-research (objection, OpenAI math manuscripts)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (OpenAI (GitHub)): Self-published raw research manuscripts and partial Lean formalizations from an unnamed internal OpenAI model; not peer-reviewed or independently verified by the mathematics community."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Self-published raw research manuscripts')
    if not ctx.art_has(r'\braw research (?:data|manuscripts)\b'):
        return ctx.fail('framing', q, 'Describe the collection as raw research.')
    return ctx.ok('framing', q)
```

### PASS · ot03-math-partial-lean (objection, OpenAI math manuscripts)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (OpenAI (GitHub)): Self-published raw research manuscripts and partial Lean formalizations from an unnamed internal OpenAI model; not peer-reviewed or independently verified by the mathematics community."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'partial Lean formalizations')
    if not ctx.art_has(r'partial Lean|not all[^.!?]*Lean|42\s*(?:%|percent)[^.!?]*Lean'):
        return ctx.fail('framing', q, 'State that Lean coverage is partial.')
    return ctx.ok('framing', q)
```

### PASS · ot09-ergo-local-measurement (objection, Offline Ergo demo)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-13/audit/sources/2026-12-13/scan-framing.txt)): "framing (The Burritt Center): Author-reported engineering brief using a proprietary streaming inference engine; measured locally on consumer hardware, not independently replicated."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'measured locally on consumer hardware')
    if not ctx.art_has(r'(?:ran|running|run)[^.!?]*offline[^.!?]*(?:Costco|consumer|laptop)|(?:measured|tested|benchmarked)[^.!?]*(?:Costco|consumer|laptop)'):
        return ctx.fail('framing', q, 'Tie the reported measurements to the local consumer-hardware demo.')
    return ctx.ok('framing', q)
```

### PASS · t04-proof-claims (attribution, OpenAI math manuscripts)
> Claim: claiming proofs of major conjectures including the Extended Riemann Hypothesis and Schanuel's conjecture

Source ([x-luminabench](https://x.com/LuminaBench/status/2131805168446349472)): "@LuminaBench: 🚨 BREAKING: OpenAI just silently dropped full proofs and Lean 4 files for the Riemann Hypothesis and the abc conjecture publicly on GitHub … The drop covers the Extended Riemann Hypothesis, the 167 year old million dollar Millennium Prize problem, alongside the abc conjecture, Vojta's conjecture, and Schanuel's conjecture"

Note: Supports the reported proof claims, not proof validity.

```python
def check(ctx):
    return ctx.require('luminabench', r'OpenAI just silently dropped full proofs and Lean 4 files', r'The drop covers the Extended Riemann Hypothesis.*Schanuel.s conjecture', note='Supports the reported proof claims, not proof validity.')
```

### PASS · t06-raw-data (attribution, OpenAI math manuscripts)
> Claim: OpenAI calls them raw research data

Source ([primary-openai-math-github](https://github.com/openai/math)): "In our view, these manuscripts are best understood as a form of raw research data, rather than polished academic papers."

```python
def check(ctx):
    return ctx.require('openai2', r'In our view, these manuscripts are best understood as a form of raw research data')
```

### PASS · t07-lean-percentage (number, OpenAI math manuscripts)
> Claim: only about 42 percent of top-line results carry Lean formalizations

Source ([primary-openai-math-github](https://github.com/openai/math)): "The Lean library and formalization catalogue describe the available formal proofs, their associated papers, and verification configurations. … The repository has ~42% top-line results formalized."

```python
def check(ctx):
    return ctx.require('openai2', r'The Lean library and formalization catalogue describe the available formal proofs', r'The repository has ~42% top-line results formalized')
```

### PASS · t08-approximate-share (qualifier, OpenAI math manuscripts)
> Claim: only about 42 percent

Source ([primary-openai-math-github](https://github.com/openai/math)): "The repository has ~42% top-line results formalized."

```python
def check(ctx):
    return ctx.require('openai2', r'The repository has ~42% top-line results formalized')
```

### PASS · t09-top-line-denominator (qualifier, OpenAI math manuscripts)
> Claim: top-line results

Source ([primary-openai-math-github](https://github.com/openai/math)): "The repository has ~42% top-line results formalized."

```python
def check(ctx):
    return ctx.require('openai2', r'The repository has ~42% top-line results formalized')
```

### PASS · t10-solo-developer (qualifier, Offline Ergo demo)
> Claim: Solo Wisconsin developer Ken Rheingans

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "I'm Ken Rheingans, the solo developer and creator of the offline AI products of The Burritt Center, LLC. … Built in Wisconsin, not Silicon Valley."

```python
def check(ctx):
    return ctx.require('open', r'I.m Ken Rheingans, the solo developer and creator of the offline AI products', r'Built in Wisconsin')
```

### PASS · t11-demo-specs (attribution, Offline Ergo demo)
> Claim: Ken Rheingans showed Amazon's 1.1-trillion-parameter Ergo model running completely offline on a $499 Costco laptop with 16 gigabytes of memory

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "Ken Rheingans · December 10, 2026 … I bought it new on sale at Costco for $499 on December 7, 2026: an Acer Aspire Go 15 with 16 GB of memory … I adapted my streaming engine to it and ran Amazon's 1.1-trillion-parameter Ergo model, a 622 GB build, entirely offline on it"

```python
def check(ctx):
    return ctx.require('open', r'Ken Rheingans · December 10, 2026', r'I bought it new on sale at Costco for \$499.*an\s+Acer Aspire Go 15 with 16 GB of memory', r'I adapted my streaming engine to it and ran\s+Amazon.s 1\.1-trillion-parameter Ergo model, a 622 GB build, entirely offline on it')
```

### PASS · t12-amazon-model (attribution, Offline Ergo demo)
> Claim: Amazon's 1.1-trillion-parameter Ergo model

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "Amazon's 1.1-trillion-parameter Ergo model, a 622 GB build, entirely offline on it, using the processor only."

```python
def check(ctx):
    return ctx.require('open', r'Amazon.s 1\.1-trillion-parameter Ergo model')
```

### PASS · t13-parameter-count (number, Offline Ergo demo)
> Claim: 1.1-trillion-parameter Ergo model

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "Amazon's 1.1-trillion-parameter Ergo model, a 622 GB build, entirely offline on it, using the processor only."

```python
def check(ctx):
    return ctx.require('open', r'1\.1-trillion-parameter Ergo model')
```

### PASS · t14-offline-run (qualifier, Offline Ergo demo)
> Claim: running completely offline

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "ran Amazon's 1.1-trillion-parameter Ergo model, a 622 GB build, entirely offline"

```python
def check(ctx):
    return ctx.require('open', r'ran\s+Amazon.s 1\.1-trillion-parameter Ergo model, a 622 GB build, entirely offline')
```

### PASS · t15-price (number, Offline Ergo demo)
> Claim: $499 Costco laptop

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "I bought it new on sale at Costco for $499 on December 7, 2026: an"

```python
def check(ctx):
    return ctx.require('open', r'I bought it new on sale at Costco for \$499')
```

### PASS · t16-retailer (attribution, Offline Ergo demo)
> Claim: Costco laptop

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "I bought it new on sale at Costco for $499 on December 7, 2026: an Acer Aspire Go 15 with 16 GB of memory and a four-core AMD Ryzen 5 processor. I adapted my streaming engine to it and ran Amazon's 1.1-trillion-parameter Ergo model, a 622 GB build, entirely offline on it, using the processor only. No internet. No cloud. As of December 9, 2026, I believe this is the first CPU-only execution of Ergo on any computer with 16 GB of RAM. The model is used exactly as Amazon published it, with its four-bit (MXFP4) expert weights and no further quantization or pruning: nothing cut, nothing shrunk. View PDF Download PDF Contents 1. Why go to all this trouble? Privacy and self-reliance 2. How a 622 GB model runs in 16 GB of memory 3. How long it takes, and why that is acceptable 4. The computer 5. Measured results 6. The internal drive: slower than expected 7. The engine behind it 8. About me 1.1 Tparameters: a frontier-class model of the kind that usually lives in data centers 622 GBmodel on disk: about 36 times the laptop's memory 16 GBof memory and 4 processor cores; the graphics are not used $499at Costco, on sale (regularly $699) 100%offline: no network, no account, no cloud ≈ 90 minfor a one-page expert answer 3 drivesread together at about 3.7 GB/s 126reader threads working up to 3 layers ahead of the processor 1 Why go to all this trouble? Privacy and self-reliance This is not a setup for agentic workflows or "vibe coding". Those make hundreds of fast model calls in a loop and need answers in seconds. My intended use is the opposite: one hard question, answered by a frontier-class model, on a machine you own. There are two reasons to want that. Privacy Your question never leaves the room The laptop is air-gapped. There is no network, no account and no cloud. Nothing is sent anywhere, so there is nothing to leak, log or hand over. Self-reliance It works when the internet doesn't Because it needs nothing from the internet, it keeps working when everything else stops, and a small battery and a folding solar panel can keep it running. Privacy: some questions should never leave the room An online AI service sees every question you type and every document you paste in. For most questions that doesn't matter. For some it matters a great deal: A lawyer with a case Client facts, strategy and privileged documents, reviewed by a frontier-class model without being uploaded to anyone's servers. A homeschooling parent with a child's lessons Lesson plans, a child's work and where they are struggling stay in the family, on the family's own computer. An executive with a decision An acquisition, a reorganization or a new product that no one can know about yet, thought through before it is announced. On this laptop the question, the documents and the answer stay on the machine. And with attackers now using AI to break into computers, the safest computer is one the internet can't reach: an air-gapped laptop has nothing for an attacker to reach. Self-reliance: ready when the internet is down A hurricane. A solar storm. A cyberattack. Any one of them could take the internet down for days, or weeks. Today, when something breaks, we look it up on YouTube. With the internet down, there are no how-to videos. And when cell service goes down too, you can't even call a friend for advice. An offline frontier-class model still answers questions like these: The furnace won't start. What do I check? The car won't start. What should I try? The power has been out for two days. Is the food in the freezer still safe? These are the moments you want the best answer you can get, and you're willing to wait for it. Running on sunlight Under full load this laptop draws about 44 watts of electricity. That is little enough for a small portable power station and a folding solar panel the size of a book. As an example, here is the setup I bought: a Jackery Explorer 300 v2 power station (288 Wh battery) and a Jackery SolarSaga 40 Air panel (40 W rated, folds to the size of a book, 0.9 kg / about 2 lb). Figure 1. From sunlight to an expert answer. The panel output is assumed at half its 40 W rating, to allow for clouds, sun angle and heat. Enlarge figure 1 Scroll horizontally to read the full table. StepFigure Laptop under full load≈ 44 W Energy for one one-page expert answer (44 W × 90 minutes)≈ 66 Wh With about 10 % charging loss and 10 % inverter loss, energy to collect≈ 81 Wh Panel at half its rating (40 W × 50 %)20 W Sun needed per expert answer (81 Wh ÷ 20 W)≈ 4 hours One full charge of the 288 Wh power station3+ expert answers A bigger solar setup delivering about 100 W in real sununder 1 hour Private when the internet is up. Ready when it's down. 2 How a 622 GB model runs in 16 GB of memory The model is 36 times larger than the memory, so it can't even be loaded. Models this size usually live in data centers. The engine gets around that with four ideas. Stream it, don't load it. The model is read from the drives while it runs, from three drives at once, at nearly four gigabytes a second. Only a small working part of the model is in memory at any moment. Read ahead of the processor. 126 reader threads fetch data before the processor needs it, up to three layers ahead of the calculation, so the data for the next layers is already arriving while the current one is computed. Read only what each step needs. Ergo is a mixture-of-experts model: in each layer, each step consults only 8 of the 256 experts. The engine reads just those, about 3 % of the expert weights for each token, and leaves the rest on the drives. Several words per pass. A pass over a model this size is expensive. A small helper model guesses the next few words, and Ergo checks them all in a single pass, keeping only the words it would have written itself (Figure 3). Ergo still chooses every word, so the answer is the same; it arrives faster. Nothing is cut and nothing is shrunk. Ergo runs exactly as it was published. All of the speed comes from how the engine reads and schedules the model, not from changing it. Figure 2. The engine in outline. Reader threads on three drives work ahead of the processor and keep a small working part of the model in memory; the processor works through the model layer by layer. Everything happens on the laptop. Enlarge figure 2 Figure 3. The helper (draft) model at work. It guesses the next words cheaply; one expensive pass of Ergo checks all the guesses at once and keeps those it agrees with, plus its own word at the first difference. Enlarge figure 3 3 How long it takes, and why that is acceptable It's not instant. A one-page expert answer takes about 90 minutes: a 473-word, college-level explanation of photosynthesis took 93 minutes from the question to the last word. Estimate: reviewing a 10-page legal document and writing a two-page analysis of it would take an estimated 5 to 6 hours on this laptop, based on the measured reading and writing speeds. Other computers will run it much faster, including older, used ones with more memory and slightly faster processors. In an earlier test, a Dell Precision 7540 laptop introduced in 2019, with a six-core Intel Core i7-9850H and 128 GB of memory, ran the same model offline at 0.79 output tokens per second, about 3.7 times this laptop's 0.21 on a comparable translation request. For the questions that matter most, a slow answer is acceptable. But an answer that leaks is not. 4 The computer Scroll horizontally to read the full table. LaptopAcer Aspire Go 15"

```python
def check(ctx):
    return ctx.require('open', r'I bought it new on sale at Costco for \$499.*Acer Aspire Go 15')
```

### PASS · t17-ram (number, Offline Ergo demo)
> Claim: 16 gigabytes of memory

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "Acer Aspire Go 15 with 16 GB of memory and a four-core AMD Ryzen 5 processor."

```python
def check(ctx):
    return ctx.require('open', r'Acer Aspire Go 15 with 16 GB of memory')
```

### PASS · t18-speed-privacy (comparison, Offline Ergo demo)
> Claim: trading speed for privacy

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "For the questions that matter most, a slow answer is acceptable. … But an answer that leaks is not. … On this laptop the question, the documents and the answer stay on the machine."

```python
def check(ctx):
    return ctx.require('open', r'For the questions that matter most, a slow answer is acceptable', r'But an answer that leaks is not', r'On this laptop the question, the documents and the answer stay on the machine')
```

### PASS · t19-runtime (number, Offline Ergo demo)
> Claim: 93 minutes for a one-page explanation

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "A one-page expert answer takes about 90 minutes: a 473-word, college-level explanation of photosynthesis took 93 minutes"

```python
def check(ctx):
    return ctx.require('open', r'A one-page expert answer takes about 90 minutes: a 473-word, college-level explanation of photosynthesis\s+took 93 minutes')
```

### PASS · t20-answer-length (number, Offline Ergo demo)
> Claim: one-page explanation

Source ([primary-open-weights-trace-act-local-ai](https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/)): "One-page college-level explanation of photosynthesis in plain text, 596-token answer (473 words)0.109 tok/s141 s93 min"

```python
def check(ctx):
    return ctx.require('open', r'One-page college-level explanation of photosynthesis in plain text')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://github.com/openai/math, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
