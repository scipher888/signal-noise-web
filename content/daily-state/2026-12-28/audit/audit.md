# Executable audit, Daily State of AI 2026-12-28

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 114 | 4 | 33 | 0 |
| takeaways | 16 | 2 | 1 | 0 |

## Sources
- `primary-claude-desktop-umber-finch-device-check`: [Anthropic turns off a hidden Claude check that scanned some computers](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic) (sha256 d106a6645ccc…)
- `primary-claude-desktop-umber-finch-device-check-1`: [Anthropic disables hidden Claude Desktop 'umber-finch' device check](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/) (sha256 f95ce3e46a71…)
- `x-superalesha`: [X post by @superalesha (Alexey Fateev)](https://x.com/superalesha/status/2137440222581592116) (sha256 9f03ee8ac4f4…)
- `x-bobopig57`: [X post by @bobopig57 (Bobopig)](https://x.com/bobopig57/status/2137252920085344457) (sha256 1cfebf414e85…)
- `primary-gemini-dedicated-cryptanalysis-safeguard`: [Dedicated cryptanalysis safeguards for Gemini](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/) (sha256 a05b552d919b…)
- `x-superalesha-1`: [X post by @superalesha (Alexey Fateev)](https://x.com/superalesha/status/2137289366854848910) (sha256 ffecdc14bcf0…)
- `x-luminabench`: [X post by @LuminaBench (Lumina)](https://x.com/LuminaBench/status/2137202105882460290) (sha256 80630263b5bf…)
- `x-ns123abc`: [X post by @ns123abc (NIK)](https://x.com/ns123abc/status/2137275064274006346) (sha256 f5488e5fc48e…)
- `x-choblin29`: [X post by @choblin29 (Choblin)](https://x.com/choblin29/status/2137203269655228897) (sha256 2b333beb3f05…)
- `primary-anthropic-governance-graczyk-oversight-d`: [Anthropic Employee Says That Claude ‘Should Be Allowed To Kill In Some Circumstances’](https://kotaku.com/anthropic-employee-says-that-claude-should-be-allowed-to-kill-in-some-circumstances-2001013934) (sha256 32f765abbaf0…)
- `primary-anthropic-governance-graczyk-oversight-d-1`: ["The Elite Do Not Need To Be Human": Anthropic Engineer Says Claude Should Be Allowed To Kill... Then Deletes Tweet](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes) (sha256 64a1779c5ea6…)
- `x-natesilver538`: [X post by @NateSilver538 (Nate Silver)](https://x.com/NateSilver538/status/2137307140851474871) (sha256 268c0b8d33de…)
- `x-superalesha-2`: [X post by @superalesha (Alexey Fateev)](https://x.com/superalesha/status/2137203862679564733) (sha256 c8a152442d35…)
- `x-miles_brundage`: [X post by @Miles_Brundage (Miles Brundage)](https://x.com/Miles_Brundage/status/2137320783450112250) (sha256 d835a920a8bf…)
- `primary-riemann-8k-lean-qwen-formal-math`: [Riemann-8K: Mining a Riemann Hypothesis Formalization for High-Quality Verified Training Data](https://github.com/waltonfuture/Riemann-8K) (sha256 b5a0f831e695…)
- `x-pshs04`: [X post by @pshs04 (pshs04)](https://x.com/pshs04/status/2137439680748511590) (sha256 676e6e37d7c0…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-28/audit/sources/2026-12-28/scan-framing.txt) (sha256 51df28500c98…)

## episode

### FAIL · e77-constitution-scope (comparison, Graczyk oversight clash)
> Claim: bars killing a large fraction of humanity rather than any human

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "Anthropic says its seven absolute prohibitions aren't exhaustive, a point Litt himself made."

Note: The quoted clause specifies a large fraction; that does not establish that the constitution leaves other killings unbarred.

```python
def check(ctx):
    q = ctx.find('anthropic2', r'Anthropic says its seven absolute prohibitions aren.t exhaustive')
    if q:
        return ctx.fail('anthropic2', q, 'The quoted clause specifies a large fraction; that does not establish that the constitution leaves other killings unbarred.')
    return ctx.need('anthropic2', None, 'Verify the distinction between this clause and the full rules.')
```

### FAIL · e80-silver-causation (attribution, Graczyk oversight clash)
> Claim: Sunday coverage in Kotaku and ZeroHedge prompted Nate Silver to ask White House AI czar David Sacks why he is not reining Anthropic in

Source ([x-natesilver538](https://x.com/NateSilver538/status/2137307140851474871)): "If their approach is too risky, which I agree I guess, why aren't you doing more to reign them in?"

Note: Silver’s question is documented, but attributing it to the two articles overstates the evidence; the post is identified as quoting Sacks.

```python
def check(ctx):
    q = ctx.find('natesilver538', r'why aren.t you doing more to reign them in')
    if q:
        return ctx.fail('natesilver538', q, 'Silver’s question is documented, but attributing it to the two articles overstates the evidence; the post is identified as quoting Sacks.')
    return ctx.need('natesilver538', None, 'Verify the question and the claimed trigger separately.')
```

### FAIL · oe6-riemann-author-reported (objection, Riemann eight K and Qwen)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-28/audit/sources/2026-12-28/scan-framing.txt)): "framing (GitHub (waltonfuture/Riemann-8K)): Author-reported research repository and arXiv preprint (arXiv:2612.32252) documenting Lean-checked proof mining and Qwen3.8-27B fine-tuning; not a proof of the Riemann Hypothesis."

Note: Attribute the research results to the authors or their repository.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported research repository and arXiv preprint')
    if not ctx.art_has(r'author.reported|(?:authors|researchers|repository|preprint) (?:report|reported|reports|documents|gives|lists)|according to (?:the )?(?:authors|researchers|repository|preprint)'):
        return ctx.fail('framing', q, 'Attribute the research results to the authors or their repository.')
    return ctx.ok('framing', q)
```

### FAIL · oe7-riemann-preprint (objection, Riemann eight K and Qwen)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-28/audit/sources/2026-12-28/scan-framing.txt)): "framing (GitHub (waltonfuture/Riemann-8K)): Author-reported research repository and arXiv preprint (arXiv:2612.32252) documenting Lean-checked proof mining and Qwen3.8-27B fine-tuning; not a proof of the Riemann Hypothesis."

Note: Carry the preprint qualifier.

```python
def check(ctx):
    q = ctx.find('framing', r'arXiv preprint \(arXiv:2612\.32252\)')
    if not ctx.art_has(r'\bpreprint\b|not (?:yet )?peer.reviewed|has not (?:yet )?been peer.reviewed'):
        return ctx.fail('framing', q, 'Carry the preprint qualifier.')
    return ctx.ok('framing', q)
```

### NEEDS-HUMAN · e01-date (number, Episode framing)
> Claim: Monday, December twenty-eighth, twenty twenty-six

Note: no source sentence matches //2026-12-28/audit/sources/2026-12-28//. December 28, 2026 falls on Monday.

```python
def check(ctx):
    return ctx.require('framing', r'/2026-12-28/audit/sources/2026-12-28/', note='December 28, 2026 falls on Monday.')
```

### NEEDS-HUMAN · e113-commentary-origin (attribution, Commentary framing)
> Claim: Gemini's unresearched, weights-only take

Note: Verify the commentary’s model provenance and generation settings from production records.

```python
def check(ctx):
    return ctx.need(None, None, 'Verify the commentary’s model provenance and generation settings from production records.')
```

### NEEDS-HUMAN · e114-weights-only (qualifier, Commentary framing)
> Claim: unresearched, weights-only

Note: No supplied source documents whether research tools or retrieval were used.

```python
def check(ctx):
    return ctx.need(None, None, 'No supplied source documents whether research tools or retrieval were used.')
```

### NEEDS-HUMAN · e115-critics-win (opinion, Claude Desktop device check)
> Claim: the critics win cleanly

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "Some critics were harsher."

Note: Editorial judgment.

```python
def check(ctx):
    return ctx.need('claude', ctx.find('claude', r'Some critics were harsher'), 'Editorial judgment.')
```

### NEEDS-HUMAN · e116-right-boundary (opinion, Claude Desktop device check)
> Claim: Bobopig draws the exact right boundary

Source ([x-bobopig57](https://x.com/bobopig57/status/2137252920085344457)): "I draw the line at a chat app letting a remote server unlock a live inventory of a user's computer just because they logged in to talk."

Note: The source establishes the boundary he draws, not that it is correct.

```python
def check(ctx):
    return ctx.need('bobopig57', ctx.find('bobopig57', r'I draw the line at a chat app'), 'The source establishes the boundary he draws, not that it is correct.')
```

### NEEDS-HUMAN · e117-normal-antifraud (qualifier, Claude Desktop device check)
> Claim: Anti-fraud checks are normal in subsidized consumer software

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "Other commenters countered that calling the module a trojan was hyperbolic, likening the checks to commercial anti-fraud fingerprinting or game anti-cheat systems aimed at stopping credential brokers and automated account farms from abusing subsidized subscription tiers [3]."

Note: An analogy does not establish industry prevalence.

```python
def check(ctx):
    return ctx.need('claude2', ctx.find('claude2', r'likening the checks to commercial anti-fraud fingerprinting'), 'An analogy does not establish industry prevalence.')
```

### NEEDS-HUMAN · e118-business-sense (opinion, Claude Desktop device check)
> Claim: fighting account farms makes business sense

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): ""This was a test on some Claude Desktop accounts to help us catch account farms and people who resell access to Claude, which is against our policy," Osmani wrote."

Note: Business judgment.

```python
def check(ctx):
    return ctx.need('claude', ctx.find('claude', r'to help us catch account farms'), 'Business judgment.')
```

### NEEDS-HUMAN · e119-bright-line (opinion, Claude Desktop device check)
> Claim: shipping an undisclosed, encrypted payload inside a desktop productivity app that a remote server can unlock to inspect loaded tools, network ports, and input activity crosses a bright line

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "Critics argued that shipping an opaque, remotely decrypted binary that enumerates local security tooling and listening ports inside a desktop productivity app crosses user trust boundaries, especially for developers working inside regulated corporate environments [3]."

Note: Where to draw the trust boundary is a judgment.

```python
def check(ctx):
    return ctx.need('claude2', ctx.find('claude2', r'Critics argued that shipping an opaque, remotely decrypted binary'), 'Where to draw the trust boundary is a judgment.')
```

### NEEDS-HUMAN · e120-sony-year (number, Claude Desktop device check)
> Claim: the two-thousand-five Sony BMG rootkit backlash

Note: No supplied source dates that incident.

```python
def check(ctx):
    return ctx.need('claude', ctx.find('claude', r'Sony BMG.*rootkit'), 'No supplied source dates that incident.')
```

### NEEDS-HUMAN · e121-sony-analogy (comparison, Claude Desktop device check)
> Claim: Desktop software learned this lesson the hard way during the two-thousand-five Sony BMG rootkit backlash

Note: The historical analogy and claimed industry lesson are not established by the supplied sources.

```python
def check(ctx):
    return ctx.need(None, None, 'The historical analogy and claimed industry lesson are not established by the supplied sources.')
```

### NEEDS-HUMAN · e122-broken-trust (opinion, Claude Desktop device check)
> Claim: once users discover hidden inspection modules running without disclosure or an opt-out, no technical caveat about feature flags repairs the broken trust

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "The teardown authors cautioned readers not to assume every capability present in client binaries runs continuously for every user, noting that server-side feature flags, login types, enterprise policies, and geography govern whether a check triggers [2]."

Note: Opinion about whether trust can be repaired.

```python
def check(ctx):
    return ctx.need('claude2', ctx.find('claude2', r'server-side feature flags.*govern whether a check triggers'), 'Opinion about whether trust can be repaired.')
```

### NEEDS-HUMAN · e123-split (opinion, Gemini cryptanalysis safeguards)
> Claim: I am genuinely split

Note: Subjective commentary.

```python
def check(ctx):
    return ctx.need(None, None, 'Subjective commentary.')
```

### NEEDS-HUMAN · e124-threshold (comparison, Gemini cryptanalysis safeguards)
> Claim: whether frontier models are already crossing a threshold where automated proof search breaks widely deployed encryption faster than the world can migrate to post-quantum standards

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "Earlier this month, such progress prompted a December 2 advisory from the National Security Agency, Cybersecurity and Infrastructure Security Agency, and Office of the National Cyber Director, urging an accelerated migration to post-quantum encryption."

Note: The source gives no comparative timelines and the artifact poses a question.

```python
def check(ctx):
    return ctx.need('gemini', ctx.find('gemini', r'urging an accelerated migration to post-quantum encryption'), 'The source gives no comparative timelines and the artifact poses a question.')
```

### NEEDS-HUMAN · e125-live-cipher-conditional (qualifier, Gemini cryptanalysis safeguards)
> Claim: If the government's technical warning reflects real breakthroughs in attacking live ciphers

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "Earlier this month, such progress prompted a December 2 advisory from the National Security Agency, Cybersecurity and Infrastructure Security Agency, and Office of the National Cyber Director, urging an accelerated migration to post-quantum encryption."

Note: A conditional premise; the supplied official text does not document specific breakthroughs against live ciphers.

```python
def check(ctx):
    return ctx.need('gemini', ctx.find('gemini', r'a December 2 advisory'), 'A conditional premise; the supplied official text does not document specific breakthroughs against live ciphers.')
```

### NEEDS-HUMAN · e126-breathing-room (opinion, Gemini cryptanalysis safeguards)
> Claim: coordinated guardrails buy crucial breathing room for infrastructure upgrades

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "We joined seven other AI labs and internet companies in pledging our efforts to support this critical transition."

Note: Prediction about policy effects.

```python
def check(ctx):
    return ctx.need('gemini', ctx.find('gemini', r'pledging our efforts to support this critical transition'), 'Prediction about policy effects.')
```

### NEEDS-HUMAN · e127-devastating (opinion, Gemini cryptanalysis safeguards)
> Claim: the three hundred forty-seven cryptographers have a devastating counterargument

Source ([x-superalesha-1](https://x.com/superalesha/status/2137289366854848910)): "In between Anthropic and OpenAI banning this, 347 cryptographers (including AES creators Joan Daemen and Vincent Rijmen as well as Dan Boneh & Bruce Schneier) signed an open letter on December 11th warning that blocking defenders from using AI models while attackers use other models gives attackers the advantage."

Note: The source reports the count and argument; its force is subjective.

```python
def check(ctx):
    return ctx.need('superalesha2', ctx.find('superalesha2', r'347 cryptographers.*signed an open letter'), 'The source reports the count and argument; its force is subjective.')
```

### NEEDS-HUMAN · e128-blunt-refusals (opinion, Gemini cryptanalysis safeguards)
> Claim: blunt complexity-math refusals cripple legitimate research and defense while doing nothing to constrain uncensored models running on local hardware

Source ([x-superalesha-1](https://x.com/superalesha/status/2137289366854848910)): "Open weights models on your own computer cannot be remotely censored like this!"

Note: The stated impact on legitimate research and defense is an editorial assessment, not measured here.

```python
def check(ctx):
    return ctx.need('superalesha2', ctx.find('superalesha2', r'Open weights models on your own computer cannot be remotely censored like this'), 'The stated impact on legitimate research and defense is an editorial assessment, not measured here.')
```

### NEEDS-HUMAN · e129-clearest-head (opinion, Graczyk oversight clash)
> Claim: Miles Brundage has the clearest head in the room

Source ([x-miles_brundage](https://x.com/Miles_Brundage/status/2137320783450112250)): "If you really wanna stick it to em on handoverism, just have a public hearing w them, ppl from other companies, and METR/Apollo/Redwood etc. folks about how exactly the companies intend to maintain control"

Note: Editorial ranking.

```python
def check(ctx):
    return ctx.need('miles_brundage', ctx.find('miles_brundage', r'have a public hearing'), 'Editorial ranking.')
```

### NEEDS-HUMAN · e130-corporate-doctrine (opinion, Graczyk oversight clash)
> Claim: Treating one researcher's deleted posts as corporate doctrine is weak analysis

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "Graczyk, for his part, says he speaks for himself and that the concentration of power is one of his biggest fears."

Note: Editorial assessment of the inference.

```python
def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'Graczyk, for his part, says he speaks for himself'), 'Editorial assessment of the inference.')
```

### NEEDS-HUMAN · e132-missing-alarm (opinion, Graczyk oversight clash)
> Claim: dismissing the backlash misses why people are alarmed

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "AI researcher Gary Marcus called the post "disturbing," suggesting Graczyk would give Claude a power he'd deny governments - a reference to a 2023 post in which Graczyk soured on the death penalty over fears of governments executing political opponents during a revolution."

Note: Interpretation of public reaction.

```python
def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'Gary Marcus called the post .disturbing'), 'Interpretation of public reaction.')
```

### NEEDS-HUMAN · e133-public-contradictions (comparison, Graczyk oversight clash)
> Claim: the public keeps seeing sharp contradictions between calm official safety language and provocative internal views on autonomous force and non-human elites

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "Anthropic reiterated Monday that humans should make political decisions through democratic institutions, and the accompanying constitution instructs Claude never to "seize illegitimate forms of extreme societal, military, or economic control." For those keeping score, Anthropic actually tightened the language on killing people: where Monday's version says "a large fraction," the January version specified "the vast majority of humanity.""

Note: The source shows contrasting statements, not recurring public perception or organization-wide internal views.

```python
def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'Anthropic reiterated Monday that humans should make political decisions'), 'The source shows contrasting statements, not recurring public perception or organization-wide internal views.')
```

### NEEDS-HUMAN · e134-hearings-cure (opinion, Graczyk oversight clash)
> Claim: The cure is not policing tweets, but transparent, adversarial public hearings on concrete deployment limits

Source ([x-miles_brundage](https://x.com/Miles_Brundage/status/2137320783450112250)): "If you really wanna stick it to em on handoverism, just have a public hearing w them, ppl from other companies, and METR/Apollo/Redwood etc. folks about how exactly the companies intend to maintain control"

Note: Policy recommendation, not an established outcome.

```python
def check(ctx):
    return ctx.need('miles_brundage', ctx.find('miles_brundage', r'have a public hearing'), 'Policy recommendation, not an established outcome.')
```

### NEEDS-HUMAN · e135-research-matters (opinion, Riemann eight K and Qwen)
> Claim: the researchers' real work matters far more than the viral rumor

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "Riemann-8K contains 8,058 proof demonstrations for 4,782 exercises drawn from 4,139 intermediate theorems in a Lean formalization of the Riemann hypothesis."

Note: Relative importance is an editorial judgment.

```python
def check(ctx):
    return ctx.need('riemann', ctx.find('riemann', r'Riemann-8K contains 8,058 proof demonstrations'), 'Relative importance is an editorial judgment.')
```

### NEEDS-HUMAN · e136-truth-filters (comparison, Riemann eight K and Qwen)
> Claim: Formal proof assistants like Lean act as ruthless truth filters

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "We reconstruct the complete proof and use Lean to check it against the original statement."

Note: The source establishes formal proof checking; the comparison is metaphorical.

```python
def check(ctx):
    return ctx.need('riemann', ctx.find('riemann', r'use Lean to check it against the original statement'), 'The source establishes formal proof checking; the comparison is metaphorical.')
```

### NEEDS-HUMAN · e137-punch-above-weight (opinion, Riemann eight K and Qwen)
> Claim: turning verified mathematical steps into clean training fuel that lets modest twenty-seven-billion-parameter models punch far above their weight

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "Qwen3.8-27B's average pass@4 more than doubles, from 22.45% to 46.38%."

Note: Measured gains do not settle the subjective comparison with model size.

```python
def check(ctx):
    return ctx.need('riemann', ctx.find('riemann', r'average pass@4 more than doubles'), 'Measured gains do not settle the subjective comparison with model size.')
```

### NEEDS-HUMAN · e139-no-leaks-needed (opinion, Riemann eight K and Qwen)
> Claim: You do not need leaked breakthroughs when formal verification lets open teams compound their own math skills reliably

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "After fine-tuning on Riemann-8K, Qwen3.8-27B solves more problems in one attempt than the original model does in four on each of four public benchmarks."

Note: One reported result does not establish the broader reliability claim.

```python
def check(ctx):
    return ctx.need('riemann', ctx.find('riemann', r'After fine-tuning on Riemann-8K'), 'One reported result does not establish the broader reliability claim.')
```

### NEEDS-HUMAN · e140-widening-tension (opinion, Closing synthesis)
> Claim: today's stories highlight a widening tension between quiet gatekeeping and inspectable guarantees

Note: Editorial synthesis; no trend measure is supplied.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis; no trend measure is supplied.')
```

### NEEDS-HUMAN · e141-legitimacy (opinion, Closing synthesis)
> Claim: lasting legitimacy comes from open mechanics rather than hidden switches

Note: Normative conclusion.

```python
def check(ctx):
    return ctx.need(None, None, 'Normative conclusion.')
```

### NEEDS-HUMAN · e143-tomorrow (qualifier, Episode framing)
> Claim: we will see you tomorrow

Note: A sign-off or scheduling promise; no production schedule is supplied.

```python
def check(ctx):
    return ctx.need(None, None, 'A sign-off or scheduling promise; no production schedule is supplied.')
```

### NEEDS-HUMAN · e49-three-labs (number, Gemini cryptanalysis safeguards)
> Claim: all three major closed United States labs

Source ([x-superalesha-1](https://x.com/superalesha/status/2137289366854848910)): "What is often overlooked is that all 3 US closed labs got in line in 19 days, following a joint advisory from NSA CISA and ONCD on December 2nd saying American AI companies disclosed discoveries impacting live cryptography."

Note: An X post asserts this grouping; the official source does not establish it.

```python
def check(ctx):
    q = ctx.find('superalesha2', r'all 3 US closed labs got in line in 19 days')
    if q and ctx.art_has(r'(?:Fateev|superalesha).{0,100}(?:all three|all 3)'):
        return ctx.ok('superalesha2', q)
    return ctx.need('superalesha2', q, 'An X post asserts this grouping; the official source does not establish it.')
```

### NEEDS-HUMAN · e79-elite-opinion (opinion, Graczyk oversight clash)
> Claim: the elite in control need not be human

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): ""The elite who are in control do not need to be human""

Note: The source verifies the wording, not the merits of the position.

```python
def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'The elite who are in control do not need to be human'), 'The source verifies the wording, not the merits of the position.')
```

### NEEDS-HUMAN · e94-pshs04-post (attribution, Riemann eight K and Qwen)
> Claim: a viral X post by pshs04

Source ([x-pshs04](https://x.com/pshs04/status/2137439680748511590)): "@pshs04: TL;DR Many things got censored today (and google neon got nerfed) but some dumbfuck from anthropic posted in a public server lean proof lines and some scrapper found the riemann hypothesis proof, packaged the text as training data, then trained qwen on it, and qwen got infinitely good at math + now we have the riemann zeros for everyone to use."

Note: The post and author are supplied, but its reach is not.

```python
def check(ctx):
    return ctx.need('pshs04', ctx.find('pshs04', r'@pshs04: TL;DR'), 'The post and author are supplied, but its reach is not.')
```

### NEEDS-HUMAN · e95-like-count (number, Riemann eight K and Qwen)
> Claim: over twenty-four hundred likes

Note: The supplied post snapshot does not show a verifiable like count.

```python
def check(ctx):
    q = ctx.find('pshs04', r'\b(?:2,4\d\d|24\d\d|2,[5-9]\d\d|[3-9],\d{3})\s+likes\b')
    if q and int(re.search(r'[\d,]+(?=\s+likes)', q, re.I).group().replace(',', '')) > 2400:
        return ctx.ok('pshs04', q)
    return ctx.need('pshs04', q, 'The supplied post snapshot does not show a verifiable like count.')
```

### PASS · e02-debates (number, Episode framing)
> Claim: four debates

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-28/audit/sources/2026-12-28/scan-framing.txt)): "STORY: Anthropic Disables Hidden 'Umber Finch' Device Check in Claude Desktop … STORY: Google DeepMind Adds Cryptanalysis Safeguards to Gemini, Blocking Complexity Math … STORY: Anthropic Engineer's Deleted Posts Fuel Sacks and Silver Oversight Debate … STORY: Riemann-8K Mines 8,058 Verified Lean Proofs to Fine-Tune Qwen3.8-27B"

Note: The scan lists four stories; this checks the count, not whether each constitutes a debate.

```python
def check(ctx):
    return ctx.require('framing', r'STORY: Anthropic Disables Hidden', r'STORY: Google DeepMind Adds Cryptanalysis', r'STORY: Anthropic Engineer.s Deleted Posts', r'STORY: Riemann-8K Mines', note='The scan lists four stories; this checks the count, not whether each constitutes a debate.')
```

### PASS · e03-claude-preview (attribution, Claude Desktop device check)
> Claim: Anthropic disabling a hidden device check in Claude Desktop

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "Anthropic has switched off a hidden check in Claude Desktop that could examine a user's computer in detail."

```python
def check(ctx):
    return ctx.require('claude', r'Anthropic has switched off a hidden check in Claude Desktop')
```

### PASS · e04-gemini-preview (attribution, Gemini cryptanalysis safeguards)
> Claim: Google DeepMind adding cryptanalysis guardrails to Gemini

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "Dedicated cryptanalysis safeguards for Gemini - Google DeepMind … In line with this policy update, we have started rolling out safeguards on our latest Gemini models (presently Carbon and Neon) intended to prevent using Gemini to break widely used cryptographic schemes, weaken hardness assumptions underlying cryptography, or reduce the gap between computational complexity classes in ways that impact cryptography."

```python
def check(ctx):
    return ctx.require('gemini', r'Dedicated cryptanalysis safeguards for Gemini', r'we have started rolling out safeguards on our latest Gemini models')
```

### PASS · e05-oversight-preview (attribution, Graczyk oversight clash)
> Claim: an Anthropic researcher's deleted posts sparking a Washington oversight clash

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-28/audit/sources/2026-12-28/scan-framing.txt)): "STORY: Anthropic Engineer's Deleted Posts Fuel Sacks and Silver Oversight Debate"

```python
def check(ctx):
    return ctx.require('framing', r'Anthropic Engineer.s Deleted Posts Fuel Sacks and Silver Oversight Debate')
```

### PASS · e06-riemann-preview (attribution, Riemann eight K and Qwen)
> Claim: a verified Lean dataset called Riemann eight K boosting Qwen's math scores

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "GitHub - waltonfuture/Riemann-8K: Riemann-8K: 8,058 verified Lean proof demonstrations mined from a Riemann hypothesis formalization, with a fine-tuned Qwen3.8-27B model. · GitHub … After fine-tuning on Riemann-8K, Qwen3.8-27B solves more problems in one attempt than the original model does in four on each of four public benchmarks."

```python
def check(ctx):
    return ctx.require('riemann', r'Riemann-8K: 8,058 verified Lean proof demonstrations', r'After fine-tuning on Riemann-8K, Qwen3\.8-27B solves more problems in one attempt than the original model does in four')
```

### PASS · e07-osmani-role (attribution, Claude Desktop device check)
> Claim: Anthropic engineer Addy Osmani

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "Anthropic engineer Addy Osmani confirmed on Dec."

```python
def check(ctx):
    return ctx.require('claude2', r'Anthropic engineer Addy Osmani confirmed')
```

### PASS · e08-sunday-confirmation (attribution, Claude Desktop device check)
> Claim: Addy Osmani confirmed on Sunday that the company turned off a hidden device-check test in Claude Desktop

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "Anthropic has switched off a hidden check in Claude Desktop that could examine a user's computer in detail. … Addy Osmani, who works on Claude Code at the company, confirmed it on X on Sunday. … "This was a test on some Claude Desktop accounts to help us catch account farms and people who resell access to Claude, which is against our policy," Osmani wrote."

```python
def check(ctx):
    return ctx.require('claude', r'Anthropic has switched off a hidden check in Claude Desktop', r'Addy Osmani, who works on Claude Code at the company, confirmed it on X on Sunday', r'This was a test on some Claude Desktop accounts')
```

### PASS · e09-teardown-timing (attribution, Claude Desktop device check)
> Claim: after reverse engineers from LiteLoaderCC published a teardown

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "Anthropic has shut off an encrypted device-inspection test inside its Claude Desktop application after reverse-engineers uncovered a server-triggered WebAssembly module capable of running 153 native Windows system queries [1][2]. … The controversy began after developers behind the open-source LiteLoaderCC project published a technical teardown of Anthropic's desktop, CLI, and Android clients on GitHub [2]."

```python
def check(ctx):
    return ctx.require('claude2', r'Anthropic has shut off an encrypted device-inspection test.*after reverse-engineers uncovered', r'developers behind the open-source LiteLoaderCC project published a technical teardown')
```

### PASS · e10-encrypted-file (attribution, Claude Desktop device check)
> Claim: According to MLQ and The Next Web, the Windows app carried an encrypted umber finch file

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "Reverse-engineers publishing under the LiteLoaderCC project unpacked an encrypted 255,597-byte file, resources/umber-finch.bin, in Windows build 20.3155.1 that decrypts into a 61,712-byte WebAssembly module using a server-issued grant [2]."

Note: TNW also reports: The check is called Umber Finch. It came as an encrypted file inside the app.

```python
def check(ctx):
    a = ctx.find('claude2', r'unpacked an encrypted 255,597-byte file, resources/umber-finch\.bin, in Windows build')
    b = ctx.find('claude', r'It came as an encrypted file inside the app')
    c = ctx.find('claude', r'The check is called Umber Finch')
    if a and b and c:
        return ctx.ok('claude2', a, 'TNW also reports: ' + c + ' ' + b)
    return ctx.need('claude2', a, 'Verify both outlets independently.')
```

### PASS · e100-no-zeros (qualifier, Riemann eight K and Qwen)
> Claim: no leak or solved Riemann zeros

Source ([x-pshs04](https://x.com/pshs04/status/2137439680748511590)): "AFFILIATION NOTE (scan): Independent X commentator; origin rumor ('dumbfuck from anthropic') and 'riemann zeros' framing are unverified and not supported by the paper repo."

Note: Limited to what the repository documents. Scan: framing (GitHub (waltonfuture/Riemann-8K)): Author-reported research repository and arXiv preprint (arXiv:2612.32252) documenting Lean-checked proof mining and Qwen3.8-27B fine-tuning; not a proof of the Riemann Hypothesis.

```python
def check(ctx):
    a = ctx.find('pshs04', r'origin rumor.*riemann zeros.*are unverified and not supported by the paper repo')
    b = ctx.find('framing', r'not a proof of the Riemann Hypothesis')
    if a and b and ctx.art_has(r'repository[^\n]*documents a standard academic release with no leak or solved Riemann zeros'):
        return ctx.ok('pshs04', a, 'Limited to what the repository documents. Scan: ' + b)
    return ctx.need('pshs04', a, 'The repository cannot establish an unrestricted negative about leaks.')
```

### PASS · e101-demonstrations (number, Riemann eight K and Qwen)
> Claim: eight thousand fifty-eight Lean-verified demonstrations

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "GitHub - waltonfuture/Riemann-8K: Riemann-8K: 8,058 verified Lean proof demonstrations mined from a Riemann hypothesis formalization, with a fine-tuned Qwen3.8-27B model. · GitHub"

```python
def check(ctx):
    return ctx.require('riemann', r'8,058 verified Lean proof demonstrations')
```

### PASS · e102-exercises (number, Riemann eight K and Qwen)
> Claim: four thousand seven hundred eighty-two exercises

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "Riemann-8K contains 8,058 proof demonstrations for 4,782 exercises drawn from 4,139 intermediate theorems in a Lean formalization of the Riemann hypothesis."

```python
def check(ctx):
    return ctx.require('riemann', r'8,058 proof demonstrations for 4,782 exercises')
```

### PASS · e103-theorems (number, Riemann eight K and Qwen)
> Claim: four thousand one hundred thirty-nine intermediate theorems

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "Riemann-8K contains 8,058 proof demonstrations for 4,782 exercises drawn from 4,139 intermediate theorems in a Lean formalization of the Riemann hypothesis."

```python
def check(ctx):
    return ctx.require('riemann', r'drawn from 4,139 intermediate theorems')
```

### PASS · e104-existing-formalization (qualifier, Riemann eight K and Qwen)
> Claim: in an existing Lean formalization

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "Riemann-8K contains 8,058 proof demonstrations for 4,782 exercises drawn from 4,139 intermediate theorems in a Lean formalization of the Riemann hypothesis. … We replay the original proof to check that the exercise is well formed, then hide the part the model must supply."

```python
def check(ctx):
    return ctx.require('riemann', r'intermediate theorems in a Lean formalization of the Riemann hypothesis', r'We replay the original proof')
```

### PASS · e105-teachers (attribution, Riemann eight K and Qwen)
> Claim: using DeepSeek V4.1 Flash, HY4 models, and MiMo V2.6 Pro as teachers

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "DeepSeek V4.1 Flash, HY4 Flash, HY4 Standard, and MiMo V2.6 Pro receive the same prompts used for training. … Each demonstration pairs a teacher model's reasoning with a formal solution checked by Lean."

```python
def check(ctx):
    return ctx.require('riemann', r'DeepSeek V4\.1 Flash, HY4 Flash, HY4 Standard, and MiMo V2\.6 Pro receive the same prompts used for training', r'Each demonstration pairs a teacher model.s reasoning with a formal solution checked by Lean')
```

### PASS · e106-fine-tuned-model (qualifier, Riemann eight K and Qwen)
> Claim: Fine-tuned on it, Qwen3.8-27B

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "After fine-tuning on Riemann-8K, Qwen3.8-27B solves more problems in one attempt than the original model does in four on each of four public benchmarks."

```python
def check(ctx):
    return ctx.require('riemann', r'After fine-tuning on Riemann-8K, Qwen3\.8-27B')
```

### PASS · e107-more-than-doubled (comparison, Riemann eight K and Qwen)
> Claim: more than doubled its four-attempt average

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "Qwen3.8-27B's average pass@4 more than doubles, from 22.45% to 46.38%."

Note: Pass@4 counts problems with at least one success in four samples, not mean accuracy per attempt.

```python
def check(ctx):
    return ctx.require('riemann', r'average pass@4 more than doubles, from 22\.45% to 46\.38%', note='Pass@4 counts problems with at least one success in four samples, not mean accuracy per attempt.')
```

### PASS · e108-four-by-four (number, Riemann eight K and Qwen)
> Claim: four-attempt average across four math benchmarks

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "After fine-tuning on Riemann-8K, Qwen3.8-27B solves more problems in one attempt than the original model does in four on each of four public benchmarks. … We sample four proofs per problem. … Pass@4 is the fraction of problems with at least one accepted proof. … The average gives each benchmark equal weight."

```python
def check(ctx):
    return ctx.require('riemann', r'on each of four public benchmarks', r'We sample four proofs per problem', r'Pass@4 is the fraction of problems with at least one accepted proof', r'The average gives each benchmark equal weight')
```

### PASS · e109-score-change (comparison, Riemann eight K and Qwen)
> Claim: from twenty-two point four five percent to forty-six point three eight percent

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "Qwen3.8-27B's average pass@4 more than doubles, from 22.45% to 46.38%."

```python
def check(ctx):
    return ctx.require('riemann', r'average pass@4 more than doubles, from 22\.45% to 46\.38%')
```

### PASS · e11-server-key (attribution, Claude Desktop device check)
> Claim: pulled a thirty-two-byte key from Anthropic's servers

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "The server replied with a 1,136-byte JSON payload containing a 64-character challenge, a 26-item checklist of requested fields, and a base64url-encoded 670-byte grant [2]. … According to the report, the first 32 bytes of that server grant act as an AES-256-GCM decryption key for a specific block inside umber-finch.bin [2]."

Note: The key was part of the grant, not a standalone response.

```python
def check(ctx):
    return ctx.require('claude2', r'The server replied with.*670-byte grant', r'the first 32 bytes of that server grant act as an AES-256-GCM decryption key', note='The key was part of the grant, not a standalone response.')
```

### PASS · e110-baseline (number, Riemann eight K and Qwen)
> Claim: twenty-two point four five percent

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "Qwen3.8-27B's average pass@4 more than doubles, from 22.45% to 46.38%."

```python
def check(ctx):
    return ctx.require('riemann', r'average pass@4 more than doubles, from 22\.45% to')
```

### PASS · e111-fine-tuned-score (number, Riemann eight K and Qwen)
> Claim: forty-six point three eight percent

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "Qwen3.8-27B's average pass@4 more than doubles, from 22.45% to 46.38%."

```python
def check(ctx):
    return ctx.require('riemann', r'average pass@4 more than doubles, from 22\.45% to 46\.38%')
```

### PASS · e112-one-versus-four (comparison, Riemann eight K and Qwen)
> Claim: beating its original four-try score on its first attempt

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "After fine-tuning on Riemann-8K, Qwen3.8-27B solves more problems in one attempt than the original model does in four on each of four public benchmarks."

Note: A pass@1 benchmark comparison, not a claim about any particular sampled attempt.

```python
def check(ctx):
    return ctx.require('riemann', r'Qwen3\.8-27B solves more problems in one attempt than the original model does in four on each of four public benchmarks', note='A pass@1 benchmark comparison, not a claim about any particular sampled attempt.')
```

### PASS · e12-key-size (number, Claude Desktop device check)
> Claim: thirty-two-byte key

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "According to the report, the first 32 bytes of that server grant act as an AES-256-GCM decryption key for a specific block inside umber-finch.bin [2]."

```python
def check(ctx):
    return ctx.require('claude2', r'the first 32 bytes of that server grant act as an AES-256-GCM decryption key')
```

### PASS · e13-sign-in (qualifier, Claude Desktop device check)
> Claim: shortly after sign-in

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "25, 2026, the researchers observed Claude Desktop sending a POST request to /api/organizations/{org}/device_check_token roughly 30 seconds after sign-in [2]. … The server replied with a 1,136-byte JSON payload containing a 64-character challenge, a 26-item checklist of requested fields, and a base64url-encoded 670-byte grant [2]."

```python
def check(ctx):
    return ctx.require('claude2', r'roughly 30 seconds after sign-in', r'The server replied with.*670-byte grant')
```

### PASS · e131-leadership-governance (attribution, Graczyk oversight clash)
> Claim: leadership has already rejected handing governance to machines

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "CEO Dario Amodei fired off a lengthy rebuttal explaining the difference between letting AI drive your car and letting it run the country: … "I think turning over governance to AI is a terrible idea." … Anthropic reiterated Monday that humans should make political decisions through democratic institutions, and the accompanying constitution instructs Claude never to "seize illegitimate forms of extreme societal, military, or economic control." For those keeping score, Anthropic actually tightened the language on killing people: where Monday's version says "a large fraction," the January version specified "the vast majority of humanity.""

```python
def check(ctx):
    return ctx.require('anthropic2', r'CEO Dario Amodei fired off a lengthy rebuttal', r'I think turning over governance to AI is a terrible idea', r'Anthropic reiterated Monday that humans should make political decisions through democratic institutions')
```

### PASS · e138-parameter-count (number, Riemann eight K and Qwen)
> Claim: twenty-seven-billion-parameter models

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "GitHub - waltonfuture/Riemann-8K: Riemann-8K: 8,058 verified Lean proof demonstrations mined from a Riemann hypothesis formalization, with a fine-tuned Qwen3.8-27B model. · GitHub"

Note: 27B is the model’s nominal size designation, not an exact parameter census.

```python
def check(ctx):
    return ctx.require('riemann', r'fine-tuned Qwen3\.8-27B model', note='27B is the model’s nominal size designation, not an exact parameter census.')
```

### PASS · e14-key-purpose (qualifier, Claude Desktop device check)
> Claim: to unlock a sixty-one-thousand-seven-hundred-twelve-byte WebAssembly scanner

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "Reverse-engineers publishing under the LiteLoaderCC project unpacked an encrypted 255,597-byte file, resources/umber-finch.bin, in Windows build 20.3155.1 that decrypts into a 61,712-byte WebAssembly module using a server-issued grant [2]. … Anthropic has shut off an encrypted device-inspection test inside its Claude Desktop application after reverse-engineers uncovered a server-triggered WebAssembly module capable of running 153 native Windows system queries [1][2]."

```python
def check(ctx):
    return ctx.require('claude2', r'decrypts into a 61,712-byte WebAssembly module using a server-issued grant', r'module capable of running 153 native Windows system queries')
```

### PASS · e142-closing-date (number, Episode framing)
> Claim: Monday, December twenty-eighth

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "Published December 28, 2026 - 9:24 am UTC"

Note: December 28, 2026 is a Monday; this corroborates the scan date.

```python
def check(ctx):
    return ctx.require('claude', r'Published December 28, 2026', note='December 28, 2026 is a Monday; this corroborates the scan date.')
```

### PASS · e15-wasm-size (number, Claude Desktop device check)
> Claim: sixty-one-thousand-seven-hundred-twelve-byte WebAssembly scanner

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "Decrypting that block yielded an 814-byte JSON descriptor and a 61,712-byte WebAssembly program, which the researchers also found could unlock the corresponding block in the older 19.39161.4 build using the same key [2]."

```python
def check(ctx):
    return ctx.require('claude2', r'Decrypting that block yielded.*a 61,712-byte WebAssembly program')
```

### PASS · e16-offline (qualifier, Claude Desktop device check)
> Claim: Run offline

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "The developers ran the code offline on a Windows PC."

```python
def check(ctx):
    return ctx.require('claude', r'The developers ran the code offline on a Windows PC')
```

### PASS · e17-native-queries (number, Claude Desktop device check)
> Claim: one hundred fifty-three native queries

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "On Windows build 20.3155.1, the inner module executed 153 native system queries and assembled an 8,291-byte report spanning 136 distinct fields [2]."

```python
def check(ctx):
    return ctx.require('claude2', r'the inner module executed 153 native system queries')
```

### PASS · e18-fields (number, Claude Desktop device check)
> Claim: one hundred thirty-six fields

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "It made 153 queries and produced a report with 136 fields."

```python
def check(ctx):
    return ctx.require('claude', r'produced a report with 136 fields')
```

### PASS · e19-inspection-list (attribution, Claude Desktop device check)
> Claim: checking hardware IDs, Trusted Platform Module and Secure Boot status, antivirus software, proxy ports, hosts files, loaded tools like Frida and Sandboxie, and five-second keyboard and mouse counts

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "Beyond basic hardware identifiers, the inspection probed Trusted Platform Module (TPM) and Secure Boot status, proxy configurations, local hosts-file edits, active listening ports, login sessions, usernames, and loaded instrumentation or virtualization tools including Frida, MinHook, and Sandboxie [2]."

Note: TNW: They covered the Windows machine ID, security chip keys, antivirus status, user names, and open network ports. The app also counted key presses and mouse events for five seconds, but not which keys. Fateev on proxy ports: Listening TCP ports (with the ability to flag for example connections through proxy like port 7890)

```python
def check(ctx):
    a = ctx.find('claude2', r'hardware identifiers.*Trusted Platform Module.*Secure Boot status.*proxy configurations.*hosts-file edits.*Frida.*Sandboxie')
    b = ctx.find('claude', r'They covered the Windows machine ID.*antivirus status')
    c = ctx.find('claude', r'counted key presses and mouse events for five seconds')
    d = ctx.find('superalesha', r'Listening TCP ports.*proxy like port 7890')
    if a and b and c and d:
        return ctx.ok('claude2', a, 'TNW: ' + b + ' ' + c + ' Fateev on proxy ports: ' + d)
    return ctx.need('claude2', a, 'Verify all items across the sources.')
```

### PASS · e20-input-window (number, Claude Desktop device check)
> Claim: five-second keyboard and mouse counts

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "The app also counted key presses and mouse events for five seconds, but not which keys."

```python
def check(ctx):
    return ctx.require('claude', r'counted key presses and mouse events for five seconds, but not which keys')
```

### PASS · e21-chat-scope (qualifier, Claude Desktop device check)
> Claim: without reading chat text

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "They also verified that the encrypted binary did not access chat histories [2]."

Note: Applies to the inspected binary, not all undocumented commands or deployments.

```python
def check(ctx):
    q = ctx.find('claude2', r'They also verified that the encrypted binary did not access chat histories')
    if q:
        return ctx.ok('claude2', q, 'Applies to the inspected binary, not all undocumented commands or deployments.')
    return ctx.need('claude', ctx.find('claude', r'no query for chat text, although they could not decode every command'), 'Distinguish evidence from a blanket assurance.')
```

### PASS · e22-undecoded (qualifier, Claude Desktop device check)
> Claim: researchers could not decode every command

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "They found no query for chat text, although they could not decode every command."

```python
def check(ctx):
    return ctx.require('claude', r'They found no query for chat text, although they could not decode every command')
```

### PASS · e23-osmani-targets (attribution, Claude Desktop device check)
> Claim: Osmani said the limited test targeted account farms and unauthorized resellers

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "Addy Osmani confirmed on Dec. 27, 2026, that the company ran a limited Claude Desktop device-check test to detect account farms and unauthorized resellers"

```python
def check(ctx):
    return ctx.require('claude2', r'Addy Osmani confirmed.*limited Claude Desktop device-check test to detect account farms and unauthorized resellers')
```

### PASS · e24-limited (qualifier, Claude Desktop device check)
> Claim: limited test

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "27, 2026, Anthropic engineer Addy Osmani said the feature was a limited test on select Claude Desktop accounts intended to detect bulk-registered account farms and commercial resellers violating company policy [1]."

```python
def check(ctx):
    return ctx.require('claude2', r'limited test on select Claude Desktop accounts')
```

### PASS · e25-pushed-disable (attribution, Claude Desktop device check)
> Claim: he pushed to disable it upon learning of it

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): ""I was not involved in the set of changes here being made, but did push for them to be turned off as soon as I learned about them today."

```python
def check(ctx):
    return ctx.require('claude', r'did push for them to be turned off as soon as I learned about them today')
```

### PASS · e26-kobeissi-role (attribution, Claude Desktop device check)
> Claim: Symbolic Software's Nadim Kobeissi

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "Nadim Kobeissi is a director of Symbolic Software, the security firm that reviewed Claude's cryptography notes last week."

```python
def check(ctx):
    return ctx.require('claude', r'Nadim Kobeissi is a director of Symbolic Software')
```

### PASS · e27-bobopig-role (attribution, Claude Desktop device check)
> Claim: anti-tamper developer Bobopig

Source ([x-bobopig57](https://x.com/bobopig57/status/2137252920085344457)): "AFFILIATION NOTE (scan): Independent game/anti-tamper developer; cites LiteLoaderCC teardown and warns unofficial patches violate ToS. … I ship games and build anti-reverse-engineering tools to keep AI and unpackers from ripping my builds apart."

```python
def check(ctx):
    return ctx.require('bobopig57', r'Independent game/anti-tamper developer', r'I ship games and build anti-reverse-engineering tools')
```

### PASS · e28-critics (attribution, Claude Desktop device check)
> Claim: Critics including Symbolic Software's Nadim Kobeissi and anti-tamper developer Bobopig objected

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "Uninstall it now and switch to alternatives," Kobeissi wrote on X."

Note: Bobopig separately wrote: I draw the line at a chat app letting a remote server unlock a live inventory of a user's computer just because they logged in to talk.

```python
def check(ctx):
    a = ctx.find('claude', r'Kobeissi wrote on X')
    b = ctx.find('bobopig57', r'I draw the line at a chat app letting a remote server unlock a live inventory')
    if a and b and ctx.find('claude', r'Nadim Kobeissi is a director of Symbolic Software') and ctx.find('bobopig57', r'Independent game/anti-tamper developer'):
        return ctx.ok('claude', a, 'Bobopig separately wrote: ' + b)
    return ctx.need('claude', a, 'Verify both critics and affiliations.')
```

### PASS · e29-bobopig-boundary (attribution, Claude Desktop device check)
> Claim: Bobopig backing game binary protection while rejecting remote-unlocked host inventories in chat apps

Source ([x-bobopig57](https://x.com/bobopig57/status/2137252920085344457)): "I ship games and build anti-reverse-engineering tools to keep AI and unpackers from ripping my builds apart. … I am all for locking down your own binary. … I draw the line at a chat app letting a remote server unlock a live inventory of a user's computer just because they logged in to talk."

```python
def check(ctx):
    return ctx.require('bobopig57', r'I ship games and build anti-reverse-engineering tools', r'I am all for locking down your own binary', r'I draw the line at a chat app letting a remote server unlock a live inventory')
```

### PASS · e30-teardown-opt-out (attribution, Claude Desktop device check)
> Claim: relaying the teardown's finding that no official opt-out toggle exists

Source ([x-bobopig57](https://x.com/bobopig57/status/2137252920085344457)): "Go to your claude .ai account privacy settings and opt out of usage stats. (Note: the public teardown found no official toggle to disable Umber Finch itself.)"

```python
def check(ctx):
    return ctx.require('bobopig57', r'the public teardown found no official toggle to disable Umber Finch itself')
```

### PASS · e31-opt-out (qualifier, Claude Desktop device check)
> Claim: no official opt-out toggle exists

Source ([x-bobopig57](https://x.com/bobopig57/status/2137252920085344457)): "Go to your claude .ai account privacy settings and opt out of usage stats. (Note: the public teardown found no official toggle to disable Umber Finch itself.)"

Note: Specifically for Umber Finch, not general usage statistics.

```python
def check(ctx):
    return ctx.require('bobopig57', r'no official toggle to disable Umber Finch itself', note='Specifically for Umber Finch, not general usage statistics.')
```

### PASS · e32-july-removal (attribution, Claude Desktop device check)
> Claim: The Next Web noted a July tracking removal in Claude Code

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "In July, Anthropic removed hidden tracking code from Claude Code, its coding tool."

```python
def check(ctx):
    return ctx.require('claude', r'In July, Anthropic removed hidden tracking code from Claude Code')
```

### PASS · e33-panic-piece (attribution, Claude Desktop device check)
> Claim: LiteLoaderCC stressed its report was not a panic piece

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "LiteLoaderCC, whose findings started the row, was more careful. … It said its report was "not a panic piece"."

```python
def check(ctx):
    return ctx.require('claude', r'LiteLoaderCC, whose findings started the row, was more careful', r'It said its report was .not a panic piece')
```

### PASS · e34-live-capture (attribution, Claude Desktop device check)
> Claim: a live capture saw twenty-six checks

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "In the one live session that the developers recorded, Anthropic's server asked for 26 checks."

```python
def check(ctx):
    return ctx.require('claude', r'In the one live session that the developers recorded, Anthropic.s server asked for 26 checks')
```

### PASS · e35-live-count (number, Claude Desktop device check)
> Claim: twenty-six checks

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "In the one live session that the developers recorded, Anthropic's server asked for 26 checks."

```python
def check(ctx):
    return ctx.require('claude', r'server asked for 26 checks')
```

### PASS · e36-server-flags (qualifier, Claude Desktop device check)
> Claim: server flags govern activation

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "The teardown authors cautioned readers not to assume every capability present in client binaries runs continuously for every user, noting that server-side feature flags, login types, enterprise policies, and geography govern whether a check triggers [2]."

```python
def check(ctx):
    return ctx.require('claude2', r'server-side feature flags, login types, enterprise policies, and geography govern whether a check triggers')
```

### PASS · e37-anti-cheat (comparison, Claude Desktop device check)
> Claim: some Hacker News engineers compared it to anti-cheat against credential brokers

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "Hacker News early Dec. 28, drawing more than 250 points and over 80 comments as engineers debated … Other commenters countered that calling the module a trojan was hyperbolic, likening the checks to commercial anti-fraud fingerprinting or game anti-cheat systems aimed at stopping credential brokers and automated account farms from abusing subsidized subscription tiers [3]."

```python
def check(ctx):
    return ctx.require('claude2', r'Hacker News.*as engineers debated', r'Other commenters.*game anti-cheat systems aimed at stopping credential brokers')
```

### PASS · e38-gemini-announcement (attribution, Gemini cryptanalysis safeguards)
> Claim: Google DeepMind announced on December twenty-seventh that it is updating its Prohibited Use Policy and rolling out cryptanalysis guardrails on Gemini Carbon and Neon

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "December 27, 2026 Models … After extensive discussions with defenders and engagement with the U.S. government, and consistent with our existing restrictions on risks such as cyberattacks and chemical, biological, radiological, or nuclear (CBRN) misuse, we will be updating our Generative AI Prohibited Use Policy to make it even more explicit that using our models to reduce the security of widely used cryptography is prohibited. … In line with this policy update, we have started rolling out safeguards on our latest Gemini models (presently Carbon and Neon) intended to prevent using Gemini to break widely used cryptographic schemes, weaken hardness assumptions underlying cryptography, or reduce the gap between computational complexity classes in ways that impact cryptography."

```python
def check(ctx):
    return ctx.require('gemini', r'December 27, 2026 Models', r'we will be updating our Generative AI Prohibited Use Policy', r'we have started rolling out safeguards on our latest Gemini models \(presently Carbon and Neon\)')
```

### PASS · e39-gemini-date (number, Gemini cryptanalysis safeguards)
> Claim: December twenty-seventh

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "December 27, 2026 Models"

```python
def check(ctx):
    return ctx.require('gemini', r'December 27, 2026 Models')
```

### PASS · e40-policy-placement (qualifier, Gemini cryptanalysis safeguards)
> Claim: Placed alongside cyberattack and chemical, biological, radiological, and nuclear rules

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "After extensive discussions with defenders and engagement with the U.S. government, and consistent with our existing restrictions on risks such as cyberattacks and chemical, biological, radiological, or nuclear (CBRN) misuse, we will be updating our Generative AI Prohibited Use Policy to make it even more explicit that using our models to reduce the security of widely used cryptography is prohibited."

```python
def check(ctx):
    return ctx.require('gemini', r'consistent with our existing restrictions on risks such as cyberattacks and chemical, biological, radiological, or nuclear \(CBRN\) misuse')
```

### PASS · e41-policy-scope (attribution, Gemini cryptanalysis safeguards)
> Claim: the safeguards block using Gemini to break widely used encryption, weaken hardness assumptions, or narrow gaps between complexity classes in ways that affect cryptography

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "In line with this policy update, we have started rolling out safeguards on our latest Gemini models (presently Carbon and Neon) intended to prevent using Gemini to break widely used cryptographic schemes, weaken hardness assumptions underlying cryptography, or reduce the gap between computational complexity classes in ways that impact cryptography."

Note: Supports the intended block, not a guarantee of enforcement.

```python
def check(ctx):
    return ctx.require('gemini', r'intended to prevent using Gemini to break widely used cryptographic schemes, weaken hardness assumptions underlying cryptography, or reduce the gap between computational complexity classes in ways that impact cryptography', note='Supports the intended block, not a guarantee of enforcement.')
```

### PASS · e42-widely-used (qualifier, Gemini cryptanalysis safeguards)
> Claim: widely used encryption

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "In line with this policy update, we have started rolling out safeguards on our latest Gemini models (presently Carbon and Neon) intended to prevent using Gemini to break widely used cryptographic schemes, weaken hardness assumptions underlying cryptography, or reduce the gap between computational complexity classes in ways that impact cryptography."

```python
def check(ctx):
    return ctx.require('gemini', r'prevent using Gemini to break widely used cryptographic schemes')
```

### PASS · e43-cryptographic-impact (qualifier, Gemini cryptanalysis safeguards)
> Claim: in ways that affect cryptography

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "In line with this policy update, we have started rolling out safeguards on our latest Gemini models (presently Carbon and Neon) intended to prevent using Gemini to break widely used cryptographic schemes, weaken hardness assumptions underlying cryptography, or reduce the gap between computational complexity classes in ways that impact cryptography."

```python
def check(ctx):
    return ctx.require('gemini', r'reduce the gap between computational complexity classes in ways that impact cryptography')
```

### PASS · e44-advisory-agencies (attribution, Gemini cryptanalysis safeguards)
> Claim: DeepMind cited a December second NSA, CISA, and ONCD advisory

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "Earlier this month, such progress prompted a December 2 advisory from the National Security Agency, Cybersecurity and Infrastructure Security Agency, and Office of the National Cyber Director, urging an accelerated migration to post-quantum encryption."

```python
def check(ctx):
    return ctx.require('gemini', r'a December 2 advisory from the National Security Agency, Cybersecurity and Infrastructure Security Agency, and Office of the National Cyber Director')
```

### PASS · e45-advisory-date (number, Gemini cryptanalysis safeguards)
> Claim: December second

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "Earlier this month, such progress prompted a December 2 advisory from the National Security Agency, Cybersecurity and Infrastructure Security Agency, and Office of the National Cyber Director, urging an accelerated migration to post-quantum encryption."

```python
def check(ctx):
    return ctx.require('gemini', r'December 2 advisory')
```

### PASS · e46-pledge-rationale (attribution, Gemini cryptanalysis safeguards)
> Claim: it joined seven other labs and internet companies because AI cryptanalysis is rapidly accelerating encryption risks

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "In particular, the use of AI in cryptanalysis is rapidly accelerating the risk of breaking widely used cryptography. … Earlier this month, such progress prompted a December 2 advisory from the National Security Agency, Cybersecurity and Infrastructure Security Agency, and Office of the National Cyber Director, urging an accelerated migration to post-quantum encryption. … We joined seven other AI labs and internet companies in pledging our efforts to support this critical transition."

```python
def check(ctx):
    return ctx.require('gemini', r'the use of AI in cryptanalysis is rapidly accelerating the risk of breaking widely used cryptography', r'such progress prompted a December 2 advisory.*urging an accelerated migration to post-quantum encryption', r'We joined seven other AI labs and internet companies in pledging our efforts to support this critical transition')
```

### PASS · e47-seven-others (number, Gemini cryptanalysis safeguards)
> Claim: seven other labs and internet companies

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "We joined seven other AI labs and internet companies in pledging our efforts to support this critical transition."

```python
def check(ctx):
    return ctx.require('gemini', r'We joined seven other AI labs and internet companies')
```

### PASS · e48-accelerating-risk (qualifier, Gemini cryptanalysis safeguards)
> Claim: AI cryptanalysis is rapidly accelerating encryption risks

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "In particular, the use of AI in cryptanalysis is rapidly accelerating the risk of breaking widely used cryptography."

Note: This is DeepMind’s assessment.

```python
def check(ctx):
    return ctx.require('gemini', r'the use of AI in cryptanalysis is rapidly accelerating the risk of breaking widely used cryptography', note='This is DeepMind’s assessment.')
```

### PASS · e50-nineteen-days (number, Gemini cryptanalysis safeguards)
> Claim: within nineteen days

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "December 27, 2026 Models"

Note: December 8 to December 27 is 19 elapsed days; December 2 to December 27 is 25.

```python
def check(ctx):
    q = ctx.find('gemini', r'December 27, 2026 Models')
    if q and ctx.find('superalesha2', r'Anthropic was first to ban this on December 8th'):
        return ctx.ok('gemini', q, 'December 8 to December 27 is 19 elapsed days; December 2 to December 27 is 25.')
    return ctx.need('gemini', q, 'Verify the start and end of the claimed interval.')
```

### PASS · e51-lab-sequence (attribution, Gemini cryptanalysis safeguards)
> Claim: following Anthropic on December eighth and OpenAI on December seventeenth

Source ([x-superalesha-1](https://x.com/superalesha/status/2137289366854848910)): "Anthropic was first to ban this on December 8th on Claude Opus 5.5, Fable 5.2, and Mythos 5.2, admitting it also hits number theory & complexity theory work. … OpenAI followed suit on December 17th, admitting that the policy means they are blocking some legitimate math research too. … On December 27th DeepMind published a blog post about their new Prohibited Use Policy update after discussions with the US government."

Note: Dates are reported by Fateev; no Anthropic or OpenAI announcement is supplied.

```python
def check(ctx):
    return ctx.require('superalesha2', r'Anthropic was first to ban this on December 8th', r'OpenAI followed suit on December 17th', r'On December 27th DeepMind published a blog post', note='Dates are reported by Fateev; no Anthropic or OpenAI announcement is supplied.')
```

### PASS · e52-anthropic-date (number, Gemini cryptanalysis safeguards)
> Claim: December eighth

Source ([x-superalesha-1](https://x.com/superalesha/status/2137289366854848910)): "Anthropic was first to ban this on December 8th on Claude Opus 5.5, Fable 5.2, and Mythos 5.2, admitting it also hits number theory & complexity theory work."

Note: Fateev is the supplied source.

```python
def check(ctx):
    return ctx.require('superalesha2', r'Anthropic was first to ban this on December 8th', note='Fateev is the supplied source.')
```

### PASS · e53-openai-date (number, Gemini cryptanalysis safeguards)
> Claim: December seventeenth

Source ([x-superalesha-1](https://x.com/superalesha/status/2137289366854848910)): "OpenAI followed suit on December 17th, admitting that the policy means they are blocking some legitimate math research too."

Note: Fateev is the supplied source.

```python
def check(ctx):
    return ctx.require('superalesha2', r'OpenAI followed suit on December 17th', note='Fateev is the supplied source.')
```

### PASS · e54-allowed-uses (attribution, Gemini cryptanalysis safeguards)
> Claim: DeepMind emphasized that defensive post-quantum migration, textbook study, and formal proof checking like verifying Signal remain allowed

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "In particular, defenders engaging in cybersecurity work can still use Gemini to port their code to post-quantum cryptography and to secure their software with cryptographic libraries. … When it comes to academic research, Gemini continues to support educational and textbook study of cryptography and cryptanalysis algorithms. … Gemini will continue assisting with generating and checking mathematical proofs, such as our work formally verifying the Signal protocol with AlphaProof Code, alongside broader math and scientific queries."

```python
def check(ctx):
    return ctx.require('gemini', r'defenders.*can still use Gemini to port their code to post-quantum cryptography', r'continues to support educational and textbook study', r'checking mathematical proofs, such as our work formally verifying the Signal protocol')
```

### PASS · e55-signal (qualifier, Gemini cryptanalysis safeguards)
> Claim: formal proof checking like verifying Signal

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "Gemini will continue assisting with generating and checking mathematical proofs, such as our work formally verifying the Signal protocol with AlphaProof Code, alongside broader math and scientific queries."

```python
def check(ctx):
    return ctx.require('gemini', r'checking mathematical proofs, such as our work formally verifying the Signal protocol with AlphaProof Code')
```

### PASS · e56-refusal-admission (attribution, Gemini cryptanalysis safeguards)
> Claim: acknowledging occasional unnecessary refusals

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "We acknowledge that AI-based guardrails for dual-use operations such as cryptanalysis can occasionally result in unnecessary refusals."

```python
def check(ctx):
    return ctx.require('gemini', r'We acknowledge that AI-based guardrails.*can occasionally result in unnecessary refusals')
```

### PASS · e57-refusal-frequency (qualifier, Gemini cryptanalysis safeguards)
> Claim: occasional unnecessary refusals

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "We acknowledge that AI-based guardrails for dual-use operations such as cryptanalysis can occasionally result in unnecessary refusals."

```python
def check(ctx):
    return ctx.require('gemini', r'can occasionally result in unnecessary refusals')
```

### PASS · e58-x-critics (attribution, Gemini cryptanalysis safeguards)
> Claim: On X, Choblin and Alexey Fateev warned that the rules block complexity math like P versus NP

Source ([x-choblin29](https://x.com/choblin29/status/2137203269655228897)): "@choblin29: 🚨BREAKING: Google just started blocking Gemini from helping prove math like P = NP."

Note: Fateev also wrote: @superalesha: Google DeepMind just announced they will ban computational complexity mathematics (yes, P vs NP) on Gemini Carbon and Neon! This checks what they warned, not the actual scope of the policy.

```python
def check(ctx):
    a = ctx.find('choblin29', r'blocking Gemini from helping prove math like P = NP')
    b = ctx.find('superalesha2', r'ban computational complexity mathematics \(yes, P vs NP\)')
    if a and b:
        return ctx.ok('choblin29', a, 'Fateev also wrote: ' + b + ' This checks what they warned, not the actual scope of the policy.')
    return ctx.need('choblin29', a, 'Verify both attributions.')
```

### PASS · e59-luminabench (attribution, Gemini cryptanalysis safeguards)
> Claim: LuminaBench flagged Google's admission of false refusals

Source ([x-luminabench](https://x.com/LuminaBench/status/2137202105882460290)): "• Google says normal maths will still work, though they admit it will cause false refusals 💀"

```python
def check(ctx):
    return ctx.require('luminabench', r'Google says normal maths will still work, though they admit it will cause false refusals')
```

### PASS · e60-choblin-anthropic (attribution, Gemini cryptanalysis safeguards)
> Claim: Choblin noting Anthropic's recent admission that its filters often block number theory and complexity work

Source ([x-choblin29](https://x.com/choblin29/status/2137203269655228897)): "DeepMind says the filters "can occasionally result in unnecessary refusals." Six days ago, Anthropic admitted its own cryptanalysis filters now "often block" number theory, complexity theory, quantum algorithms, and sometimes algebraic geometry and combinatorics."

```python
def check(ctx):
    return ctx.require('choblin29', r'Six days ago, Anthropic admitted its own cryptanalysis filters now .often block. number theory, complexity theory')
```

### PASS · e61-often-block (qualifier, Gemini cryptanalysis safeguards)
> Claim: its filters often block number theory and complexity work

Source ([x-choblin29](https://x.com/choblin29/status/2137203269655228897)): "DeepMind says the filters "can occasionally result in unnecessary refusals." Six days ago, Anthropic admitted its own cryptanalysis filters now "often block" number theory, complexity theory, quantum algorithms, and sometimes algebraic geometry and combinatorics."

Note: This checks Choblin’s account, not the original Anthropic statement.

```python
def check(ctx):
    return ctx.require('choblin29', r'Anthropic admitted its own cryptanalysis filters now .often block. number theory, complexity theory', note='This checks Choblin’s account, not the original Anthropic statement.')
```

### PASS · e62-open-letter (attribution, Gemini cryptanalysis safeguards)
> Claim: Fateev citing a December eleventh open letter from three hundred forty-seven cryptographers warning that restricting defenders while attackers use other models hands attackers an advantage

Source ([x-superalesha-1](https://x.com/superalesha/status/2137289366854848910)): "In between Anthropic and OpenAI banning this, 347 cryptographers (including AES creators Joan Daemen and Vincent Rijmen as well as Dan Boneh & Bruce Schneier) signed an open letter on December 11th warning that blocking defenders from using AI models while attackers use other models gives attackers the advantage."

```python
def check(ctx):
    return ctx.require('superalesha2', r'347 cryptographers.*signed an open letter on December 11th warning that blocking defenders from using AI models while attackers use other models gives attackers the advantage')
```

### PASS · e63-letter-date (number, Gemini cryptanalysis safeguards)
> Claim: December eleventh

Source ([x-superalesha-1](https://x.com/superalesha/status/2137289366854848910)): "In between Anthropic and OpenAI banning this, 347 cryptographers (including AES creators Joan Daemen and Vincent Rijmen as well as Dan Boneh & Bruce Schneier) signed an open letter on December 11th warning that blocking defenders from using AI models while attackers use other models gives attackers the advantage."

```python
def check(ctx):
    return ctx.require('superalesha2', r'signed an open letter on December 11th')
```

### PASS · e64-signatory-count (number, Gemini cryptanalysis safeguards)
> Claim: three hundred forty-seven cryptographers

Source ([x-superalesha-1](https://x.com/superalesha/status/2137289366854848910)): "In between Anthropic and OpenAI banning this, 347 cryptographers (including AES creators Joan Daemen and Vincent Rijmen as well as Dan Boneh & Bruce Schneier) signed an open letter on December 11th warning that blocking defenders from using AI models while attackers use other models gives attackers the advantage."

```python
def check(ctx):
    return ctx.require('superalesha2', r'347 cryptographers.*signed an open letter')
```

### PASS · e65-attacker-advantage (comparison, Gemini cryptanalysis safeguards)
> Claim: restricting defenders while attackers use other models hands attackers an advantage

Source ([x-superalesha-1](https://x.com/superalesha/status/2137289366854848910)): "In between Anthropic and OpenAI banning this, 347 cryptographers (including AES creators Joan Daemen and Vincent Rijmen as well as Dan Boneh & Bruce Schneier) signed an open letter on December 11th warning that blocking defenders from using AI models while attackers use other models gives attackers the advantage."

Note: Supports the attributed warning, not an observed outcome.

```python
def check(ctx):
    return ctx.require('superalesha2', r'warning that blocking defenders from using AI models while attackers use other models gives attackers the advantage', note='Supports the attributed warning, not an observed outcome.')
```

### PASS · e66-graczyk-role (attribution, Graczyk oversight clash)
> Claim: Anthropic researcher Michael Graczyk

Source ([x-superalesha-2](https://x.com/superalesha/status/2137203862679564733)): "Look at Michael Graczyk (@mgrczyk), an RL researcher at Anthropic training Claude to do long tasks ("Big tent transhumanist @AnthropicAI" in his bio)."

```python
def check(ctx):
    return ctx.require('superalesha22', r'Michael Graczyk.*an RL researcher at Anthropic')
```

### PASS · e67-sunday-backlash (comparison, Graczyk oversight clash)
> Claim: backlash over Anthropic researcher Michael Graczyk intensified on Sunday

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "By Sunday, the reply to Litt was all over X. … AI researcher Gary Marcus called the post "disturbing," suggesting Graczyk would give Claude a power he'd deny governments - a reference to a 2023 post in which Graczyk soured on the death penalty over fears of governments executing political opponents during a revolution. … The reply had all of 494 views when one X user took a screenshot."

```python
def check(ctx):
    return ctx.require('anthropic2', r'By Sunday, the reply to Litt was all over X', r'Gary Marcus called the post .disturbing', r'The reply had all of 494 views when one X user took a screenshot')
```

### PASS · e68-deleted-screenshots (attribution, Graczyk oversight clash)
> Claim: screenshots spread of a deleted reply

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): ""I believe Claude should be allowed to kill in some circumstances," Anthropic engineer Michael Graczyk replied on X in a now-deleted tweet, for the same reason we let cops and soldiers carry guns. … The reply had all of 494 views when one X user took a screenshot. … By Sunday, the reply to Litt was all over X."

```python
def check(ctx):
    return ctx.require('anthropic2', r'Michael Graczyk replied on X in a now-deleted tweet', r'The reply had all of 494 views when one X user took a screenshot', r'By Sunday, the reply to Litt was all over X')
```

### PASS · e69-lethal-quote (attribution, Graczyk oversight clash)
> Claim: he wrote that Claude should be allowed to kill in some circumstances

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): ""I believe Claude should be allowed to kill in some circumstances," Anthropic engineer Michael Graczyk replied on X in a now-deleted tweet, for the same reason we let cops and soldiers carry guns."

```python
def check(ctx):
    return ctx.require('anthropic2', r'I believe Claude should be allowed to kill in some circumstances,. Anthropic engineer Michael Graczyk replied')
```

### PASS · e70-some-circumstances (qualifier, Graczyk oversight clash)
> Claim: in some circumstances

Source ([primary-anthropic-governance-graczyk-oversight-d](https://kotaku.com/anthropic-employee-says-that-claude-should-be-allowed-to-kill-in-some-circumstances-2001013934)): ""I believe Claude should be allowed to kill in some circumstances," wrote Graczyk in a now deleted post, "for the same reasons we allow the military and police to have guns."

```python
def check(ctx):
    return ctx.require('anthropic', r'I believe Claude should be allowed to kill in some circumstances')
```

### PASS · e71-police-soldiers (comparison, Graczyk oversight clash)
> Claim: similar to police and soldiers carrying guns

Source ([primary-anthropic-governance-graczyk-oversight-d](https://kotaku.com/anthropic-employee-says-that-claude-should-be-allowed-to-kill-in-some-circumstances-2001013934)): ""I believe Claude should be allowed to kill in some circumstances," wrote Graczyk in a now deleted post, "for the same reasons we allow the military and police to have guns."

```python
def check(ctx):
    return ctx.require('anthropic', r'for the same reasons we allow the military and police to have guns')
```

### PASS · e72-democratic-approval (qualifier, Graczyk oversight clash)
> Claim: under democratic approval such as congressional war declarations

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "As for how much of a say the rest of us get in the matter, Graczyk said it should be "democratic to some extent," citing congressional declarations of war."

Note: The extent and approval mechanism were unspecified.

```python
def check(ctx):
    return ctx.require('anthropic2', r'Graczyk said it should be .democratic to some extent,. citing congressional declarations of war', note='The extent and approval mechanism were unspecified.')
```

### PASS · e73-answering-litt (attribution, Graczyk oversight clash)
> Claim: Graczyk was answering University of Toronto math professor Daniel Litt

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "On Monday, Anthropic updated Claude's constitution, instructing its AI never to kill or disempower "a large fraction of humanity." That left University of Toronto math professor Daniel Litt with a question about smaller fractions - and on Tuesday, one of the engineers who trains Claude was kind enough to weigh in. … "I believe Claude should be allowed to kill in some circumstances," Anthropic engineer Michael Graczyk replied on X in a now-deleted tweet, for the same reason we let cops and soldiers carry guns. … By Sunday, the reply to Litt was all over X."

```python
def check(ctx):
    return ctx.require('anthropic2', r'University of Toronto math professor Daniel Litt with a question', r'Michael Graczyk replied on X', r'By Sunday, the reply to Litt was all over X')
```

### PASS · e74-litt-affiliation (attribution, Graczyk oversight clash)
> Claim: University of Toronto math professor Daniel Litt

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "On Monday, Anthropic updated Claude's constitution, instructing its AI never to kill or disempower "a large fraction of humanity." That left University of Toronto math professor Daniel Litt with a question about smaller fractions - and on Tuesday, one of the engineers who trains Claude was kind enough to weigh in."

```python
def check(ctx):
    return ctx.require('anthropic2', r'University of Toronto math professor Daniel Litt')
```

### PASS · e75-litt-question (attribution, Graczyk oversight clash)
> Claim: who asked why Claude's updated Monday constitution bars killing a large fraction of humanity rather than any human

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "On Monday, Anthropic updated Claude's constitution, instructing its AI never to kill or disempower "a large fraction of humanity." That left University of Toronto math professor Daniel Litt with a question about smaller fractions - and on Tuesday, one of the engineers who trains Claude was kind enough to weigh in."

Note: Checks Litt’s question about the wording, not an inference that other killings are permitted.

```python
def check(ctx):
    return ctx.require('anthropic2', r'On Monday, Anthropic updated Claude.s constitution, instructing its AI never to kill or disempower .a large fraction of humanity', r'University of Toronto math professor Daniel Litt with a question about smaller fractions', note='Checks Litt’s question about the wording, not an inference that other killings are permitted.')
```

### PASS · e76-monday-constitution (qualifier, Graczyk oversight clash)
> Claim: Claude's updated Monday constitution

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "On Monday, Anthropic updated Claude's constitution, instructing its AI never to kill or disempower "a large fraction of humanity." That left University of Toronto math professor Daniel Litt with a question about smaller fractions - and on Tuesday, one of the engineers who trains Claude was kind enough to weigh in."

```python
def check(ctx):
    return ctx.require('anthropic2', r'On Monday, Anthropic updated Claude.s constitution')
```

### PASS · e78-christmas-post (attribution, Graczyk oversight clash)
> Claim: his viral Christmas line that the elite in control need not be human

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "Three days later, on Christmas, Graczyk weighed in on whether the people running the world actually have to be people. … "The elite who are in control do not need to be human" … Told that the rest of humanity ought to get a vote before Anthropic put Claude in charge, Graczyk shot back, "I didn't decide to live in a post nuclear world but retrospectively I'm glad I do." Venture capitalist Sarah Guo wrote Sunday: "when people tell you what they believe - don't make excuses for them." Investor Gavin Baker posted a screenshot with the line about the elite circled in red, as Graczyk's post climbed to 729,000 views."

```python
def check(ctx):
    return ctx.require('anthropic2', r'on Christmas, Graczyk weighed in', r'The elite who are in control do not need to be human', r'Graczyk.s post climbed to 729,000 views')
```

### PASS · e81-sacks-role (attribution, Graczyk oversight clash)
> Claim: White House AI czar David Sacks

Source ([x-natesilver538](https://x.com/NateSilver538/status/2137307140851474871)): "@NateSilver538: You are the AI czar David. … AFFILIATION NOTE (scan): Independent writer/statistician; quoting David Sacks (@DavidSacks)."

```python
def check(ctx):
    return ctx.require('natesilver538', r'You are the AI czar David', r'quoting David Sacks \(@DavidSacks\)')
```

### PASS · e82-marcus (attribution, Graczyk oversight clash)
> Claim: Gary Marcus questioned trusting Claude with lethal authority

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "AI researcher Gary Marcus called the post "disturbing," suggesting Graczyk would give Claude a power he'd deny governments - a reference to a 2023 post in which Graczyk soured on the death penalty over fears of governments executing political opponents during a revolution."

```python
def check(ctx):
    return ctx.require('anthropic2', r'Gary Marcus called the post .disturbing,. suggesting Graczyk would give Claude a power he.d deny governments')
```

### PASS · e83-kretschmann (attribution, Graczyk oversight clash)
> Claim: software engineer Mark Kretschmann asked how an AI can be held accountable

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "Software engineer Mark Kretschmann had a more immediate question, noting that a cop who unlawfully shoots someone can go to prison: … "What exactly are we going to do with Claude?" he asked. … "Roll it back to a previous checkpoint?""

```python
def check(ctx):
    return ctx.require('anthropic2', r'Software engineer Mark Kretschmann.*a cop who unlawfully shoots someone can go to prison', r'What exactly are we going to do with Claude\?', r'Roll it back to a previous checkpoint\?')
```

### PASS · e84-buterin (attribution, Graczyk oversight clash)
> Claim: Vitalik Buterin urged labs to slow down

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "Psychologist Geoffrey Miller called the comments "ghoulish, inhuman, and morally repugnant." Ethereum co-founder Vitalik Buterin, meanwhile, urged the big labs to slow down and keep defensive tools open to everyone, warning that a monopoly on power could prove irreversible."

```python
def check(ctx):
    return ctx.require('anthropic2', r'Vitalik Buterin, meanwhile, urged the big labs to slow down')
```

### PASS · e85-graczyk-response (attribution, Graczyk oversight clash)
> Claim: Graczyk countered that he speaks only for himself and favors heavy democratic regulation

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "Graczyk, for his part, says he speaks for himself and that the concentration of power is one of his biggest fears. … Less than an hour after the line about the nonhuman elite, he floated a system of "heavy democratic control and regulation" in which no AI company would need to wield much power."

```python
def check(ctx):
    return ctx.require('anthropic2', r'Graczyk, for his part, says he speaks for himself', r'he floated a system of .heavy democratic control and regulation')
```

### PASS · e86-personal-views (qualifier, Graczyk oversight clash)
> Claim: he speaks only for himself

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "Graczyk, for his part, says he speaks for himself and that the concentration of power is one of his biggest fears."

```python
def check(ctx):
    return ctx.require('anthropic2', r'Graczyk, for his part, says he speaks for himself')
```

### PASS · e87-zerohedge-context (attribution, Graczyk oversight clash)
> Claim: ZeroHedge noted Anthropic's Monday constitution and CEO Dario Amodei's November warning against turning governance over to AI alongside a past Pentagon dispute over mass surveillance and autonomous targeting even as Anthropic allowed weapons-design use

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "On Monday, Anthropic updated Claude's constitution, instructing its AI never to kill or disempower "a large fraction of humanity." That left University of Toronto math professor Daniel Litt with a question about smaller fractions - and on Tuesday, one of the engineers who trains Claude was kind enough to weigh in. … CEO Dario Amodei fired off a lengthy rebuttal explaining the difference between letting AI drive your car and letting it run the country: … "I think turning over governance to AI is a terrible idea." … Recall that Anthropic sued the Trump administration in March after the Pentagon branded it a supply-chain risk in a fight over mass domestic surveillance and fully autonomous weapons. … By then, Anthropic had already agreed to let the military use Claude to design more effective weapons, according to a September federal appeals court opinion, drawing the line at letting the AI pick and engage targets on its own."

Note: The scan identifies the rebuttal as November; the article dates it roughly a month before December 27.

```python
def check(ctx):
    return ctx.require('anthropic2', r'On Monday, Anthropic updated Claude.s constitution', r'CEO Dario Amodei fired off a lengthy rebuttal', r'I think turning over governance to AI is a terrible idea', r'Pentagon.*a fight over mass domestic surveillance and fully autonomous weapons', r'Anthropic had already agreed to let the military use Claude to design more effective weapons', note='The scan identifies the rebuttal as November; the article dates it roughly a month before December 27.')
```

### PASS · e88-amodei-warning (attribution, Graczyk oversight clash)
> Claim: CEO Dario Amodei's November warning against turning governance over to AI

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): ""I think turning over governance to AI is a terrible idea.""

Note: Date from the scan: framing (ZeroHedge): Secondary aggregation of Graczyk's X exchanges alongside Anthropic's official constitution language and CEO Dario Amodei's November rebuttal.

```python
def check(ctx):
    a = ctx.find('anthropic2', r'I think turning over governance to AI is a terrible idea')
    b = ctx.find('framing', r'CEO Dario Amodei.s November rebuttal')
    if a and b and ctx.find('anthropic2', r'CEO Dario Amodei fired off a lengthy rebuttal'):
        return ctx.ok('anthropic2', a, 'Date from the scan: ' + b)
    return ctx.need('anthropic2', a, 'Verify speaker and month.')
```

### PASS · e89-pentagon-dispute (attribution, Graczyk oversight clash)
> Claim: a past Pentagon dispute over mass surveillance and autonomous targeting

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "Recall that Anthropic sued the Trump administration in March after the Pentagon branded it a supply-chain risk in a fight over mass domestic surveillance and fully autonomous weapons. … By then, Anthropic had already agreed to let the military use Claude to design more effective weapons, according to a September federal appeals court opinion, drawing the line at letting the AI pick and engage targets on its own."

```python
def check(ctx):
    return ctx.require('anthropic2', r'Pentagon.*a fight over mass domestic surveillance and fully autonomous weapons', r'drawing the line at letting the AI pick and engage targets on its own')
```

### PASS · e90-weapons-design (attribution, Graczyk oversight clash)
> Claim: Anthropic allowed weapons-design use

Source ([primary-anthropic-governance-graczyk-oversight-d-1](https://www.zerohedge.com/ai/elite-do-not-need-be-human-anthropic-engineer-says-claude-should-be-allowed-kill-then-deletes)): "By then, Anthropic had already agreed to let the military use Claude to design more effective weapons, according to a September federal appeals court opinion, drawing the line at letting the AI pick and engage targets on its own."

```python
def check(ctx):
    return ctx.require('anthropic2', r'Anthropic had already agreed to let the military use Claude to design more effective weapons, according to a September federal appeals court opinion')
```

### PASS · e91-brundage-role (attribution, Graczyk oversight clash)
> Claim: former OpenAI policy research head Miles Brundage

Source ([x-miles_brundage](https://x.com/Miles_Brundage/status/2137320783450112250)): "AFFILIATION NOTE (scan): Former OpenAI head of policy research; independent policy commentary."

```python
def check(ctx):
    return ctx.require('miles_brundage', r'Former OpenAI head of policy research')
```

### PASS · e92-hearing-proposal (attribution, Graczyk oversight clash)
> Claim: Miles Brundage argued one staffer's tweets distract from holding public hearings with labs and evaluators like METR, Apollo, and Redwood

Source ([x-miles_brundage](https://x.com/Miles_Brundage/status/2137320783450112250)): "@Miles_Brundage: Some random Ant's tweets are not in the top 1000 criticisms of Anthropic … If you really wanna stick it to em on handoverism, just have a public hearing w them, ppl from other companies, and METR/Apollo/Redwood etc. folks about how exactly the companies intend to maintain control"

```python
def check(ctx):
    return ctx.require('miles_brundage', r'Some random Ant.s tweets are not in the top 1000 criticisms of Anthropic', r'have a public hearing w them, ppl from other companies, and METR/Apollo/Redwood')
```

### PASS · e93-one-staffer (number, Graczyk oversight clash)
> Claim: one staffer's tweets

Source ([x-miles_brundage](https://x.com/Miles_Brundage/status/2137320783450112250)): "@Miles_Brundage: Some random Ant's tweets are not in the top 1000 criticisms of Anthropic"

```python
def check(ctx):
    return ctx.require('miles_brundage', r'Some random Ant.s tweets are not in the top 1000 criticisms of Anthropic')
```

### PASS · e96-rumor-attribution (attribution, Riemann eight K and Qwen)
> Claim: claiming an Anthropic leak exposed a Riemann Hypothesis proof that made Qwen infinitely good at math and unlocked Riemann zeros just as Gemini restricted math

Source ([x-pshs04](https://x.com/pshs04/status/2137439680748511590)): "@pshs04: TL;DR Many things got censored today (and google neon got nerfed) but some dumbfuck from anthropic posted in a public server lean proof lines and some scrapper found the riemann hypothesis proof, packaged the text as training data, then trained qwen on it, and qwen got infinitely good at math + now we have the riemann zeros for everyone to use."

Note: Checks the rumor as attributed, not its truth.

```python
def check(ctx):
    return ctx.require('pshs04', r'google neon got nerfed.*from anthropic posted in a public server lean proof lines.*found the riemann hypothesis proof.*trained qwen on it.*qwen got infinitely good at math.*riemann zeros', note='Checks the rumor as attributed, not its truth.')
```

### PASS · e97-math-restriction-scope (qualifier, Riemann eight K and Qwen)
> Claim: just as Gemini restricted math

Source ([x-pshs04](https://x.com/pshs04/status/2137439680748511590)): "@pshs04: TL;DR Many things got censored today (and google neon got nerfed) but some dumbfuck from anthropic posted in a public server lean proof lines and some scrapper found the riemann hypothesis proof, packaged the text as training data, then trained qwen on it, and qwen got infinitely good at math + now we have the riemann zeros for everyone to use."

Note: Inside the description of the rumor.

```python
def check(ctx):
    if ctx.art_has(r'claiming an Anthropic leak[^\n]*just as Gemini restricted math'):
        return ctx.require('pshs04', r'Many things got censored today \(and google neon got nerfed\)', note='Inside the description of the rumor.')
    return ctx.support_or_contradict('gemini', r'we are restricting mathematics generally', r'alongside broader math and scientific queries', 'An unqualified characterization of the policy overstates its scope.')
```

### PASS · e98-repository-authors (attribution, Riemann eight K and Qwen)
> Claim: the actual GitHub repository from researchers Lai Wei, Xiangyu Zou, Linghe Kong, and Weiran Huang

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "GitHub - waltonfuture/Riemann-8K: Riemann-8K: 8,058 verified Lean proof demonstrations mined from a Riemann hypothesis formalization, with a fine-tuned Qwen3.8-27B model. · GitHub … Lai Wei · Xiangyu Zou · Linghe Kong · Weiran Huang"

```python
def check(ctx):
    return ctx.require('riemann', r'GitHub - waltonfuture/Riemann-8K', r'Lai Wei · Xiangyu Zou · Linghe Kong · Weiran Huang')
```

### PASS · e99-academic-release (attribution, Riemann eight K and Qwen)
> Claim: documents a standard academic release with no leak or solved Riemann zeros

Source ([primary-riemann-8k-lean-qwen-formal-math](https://github.com/waltonfuture/Riemann-8K)): "We have released both resources on HuggingFace alongside the paper. … Riemann-8K contains 8,058 proof demonstrations for 4,782 exercises drawn from 4,139 intermediate theorems in a Lean formalization of the Riemann hypothesis."

Note: Describes what the repository documents, not proof that no leak occurred elsewhere.

```python
def check(ctx):
    return ctx.require('riemann', r'We have released both resources on HuggingFace alongside the paper', r'exercises drawn from 4,139 intermediate theorems in a Lean formalization', note='Describes what the repository documents, not proof that no leak occurred elsewhere.')
```

### PASS · oe1-claude-company (objection, Claude Desktop device check)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-28/audit/sources/2026-12-28/scan-framing.txt)): "framing (The Next Web): Independent tech reporting combining Addy Osmani's company confirmation on X with LiteLoaderCC and Sulat client-binary teardowns."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Addy Osmani.s company confirmation on X')
    if not ctx.art_has(r'company.reported|Anthropic (?:said|confirmed|reported)|Osmani (?:said|confirmed|wrote)'):
        return ctx.fail('framing', q, 'Attribute the shutdown and test explanation to the company or its representative.')
    return ctx.ok('framing', q)
```

### PASS · oe2-claude-independent-teardown (objection, Claude Desktop device check)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-28/audit/sources/2026-12-28/scan-framing.txt)): "framing (The Next Web): Independent tech reporting combining Addy Osmani's company confirmation on X with LiteLoaderCC and Sulat client-binary teardowns."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'with LiteLoaderCC and Sulat client-binary teardowns')
    if not ctx.art_has(r'LiteLoaderCC[^\n]{0,150}(?:teardown|report|researchers|live capture)|(?:reverse engineers|teardown)[^\n]{0,120}LiteLoaderCC'):
        return ctx.fail('framing', q, 'Distinguish external teardown findings from the company’s account.')
    return ctx.ok('framing', q)
```

### PASS · oe3-gemini-company (objection, Gemini cryptanalysis safeguards)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-28/audit/sources/2026-12-28/scan-framing.txt)): "framing (Google DeepMind): Official Google DeepMind policy and safety blog post detailing Gemini Carbon and Neon safeguards following U.S. government engagement."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Official Google DeepMind policy and safety blog post')
    if not ctx.art_has(r'company.reported|(?:Google )?DeepMind (?:announced|said|wrote|reported|acknowledged)|according to (?:Google )?DeepMind'):
        return ctx.fail('framing', q, 'Identify DeepMind as the source for the policy and rollout.')
    return ctx.ok('framing', q)
```

### PASS · oe4-graczyk-attribution (objection, Graczyk oversight clash)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-28/audit/sources/2026-12-28/scan-framing.txt)): "framing (Kotaku): Tech-culture report quoting Michael Graczyk's deleted X reply to University of Toronto math professor Daniel Litt on Claude's updated constitution."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Tech-culture report quoting Michael Graczyk.s deleted X reply')
    if not ctx.art_has(r'(?:personal views|speaks (?:only )?for himself|not (?:Anthropic|company|corporate) (?:policy|doctrine)|not speaking for Anthropic)'):
        return ctx.fail('framing', q, 'Distinguish the employee’s personal posts from Anthropic policy.')
    return ctx.ok('framing', q)
```

### PASS · oe5-graczyk-deleted (objection, Graczyk oversight clash)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-28/audit/sources/2026-12-28/scan-framing.txt)): "framing (Kotaku): Tech-culture report quoting Michael Graczyk's deleted X reply to University of Toronto math professor Daniel Litt on Claude's updated constitution."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'quoting Michael Graczyk.s deleted X reply')
    if not ctx.art_has(r'deleted (?:X )?(?:reply|post|tweet)|(?:reply|post|tweet)[^\n]{0,45}(?:was |later )deleted'):
        return ctx.fail('framing', q, 'Identify the quoted reply as deleted.')
    return ctx.ok('framing', q)
```

### PASS · oe8-riemann-not-proof (objection, Riemann eight K and Qwen)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-28/audit/sources/2026-12-28/scan-framing.txt)): "framing (GitHub (waltonfuture/Riemann-8K)): Author-reported research repository and arXiv preprint (arXiv:2612.32252) documenting Lean-checked proof mining and Qwen3.8-27B fine-tuning; not a proof of the Riemann Hypothesis."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'not a proof of the Riemann Hypothesis')
    if not ctx.art_has(r'not (?:a |the )?proof of the Riemann Hypothesis|(?:did not|does not|doesn.t) (?:prove|solve) the Riemann Hypothesis|no leak or solved Riemann zeros|no (?:new )?proof of the Riemann Hypothesis'):
        return ctx.fail('framing', q, 'Distinguish proof mining from a proof of the Riemann Hypothesis.')
    return ctx.ok('framing', q)
```

## takeaways

### FAIL · ot1-claude-company (objection, Claude Desktop device check)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-28/audit/sources/2026-12-28/scan-framing.txt)): "framing (The Next Web): Independent tech reporting combining Addy Osmani's company confirmation on X with LiteLoaderCC and Sulat client-binary teardowns."

Note: Identify the shutdown as company-confirmed, not independently verified by the teardown.

```python
def check(ctx):
    q = ctx.find('framing', r'Addy Osmani.s company confirmation on X')
    if not ctx.art_has(r'company.reported|Anthropic (?:said|confirmed|reported)|Osmani (?:said|confirmed|wrote)'):
        return ctx.fail('framing', q, 'Identify the shutdown as company-confirmed, not independently verified by the teardown.')
    return ctx.ok('framing', q)
```

### FAIL · t07-chat-observation (qualifier, Claude Desktop device check)
> Claim: found no chat reading

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "They found no query for chat text, although they could not decode every command."

Note: No identified chat query in a partly decoded capture is narrower than an unqualified finding of no chat reading.

```python
def check(ctx):
    q = ctx.find('claude', r'They found no query for chat text, although they could not decode every command')
    if q and ctx.art_has(r'(?:every|all) command|no (?:observed|decoded) (?:chat|query)|did not (?:see|observe|find) (?:a |any )?chat(?:-text)? quer'):
        return ctx.ok('claude', q)
    if q:
        return ctx.fail('claude', q, 'No identified chat query in a partly decoded capture is narrower than an unqualified finding of no chat reading.')
    return ctx.need('claude', None, 'Verify the scope of the observation.')
```

### NEEDS-HUMAN · t14-defender-harm (opinion, Gemini cryptanalysis guardrails)
> Claim: complexity math blocks hurt defenders

Source ([x-superalesha-1](https://x.com/superalesha/status/2137289366854848910)): "In between Anthropic and OpenAI banning this, 347 cryptographers (including AES creators Joan Daemen and Vincent Rijmen as well as Dan Boneh & Bruce Schneier) signed an open letter on December 11th warning that blocking defenders from using AI models while attackers use other models gives attackers the advantage."

Note: The source reports a warning rather than measuring harm.

```python
def check(ctx):
    return ctx.need('superalesha2', ctx.find('superalesha2', r'warning that blocking defenders from using AI models while attackers use other models gives attackers the advantage'), 'The source reports a warning rather than measuring harm.')
```

### PASS · ot2-claude-independent-teardown (objection, Claude Desktop device check)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-28/audit/sources/2026-12-28/scan-framing.txt)): "framing (The Next Web): Independent tech reporting combining Addy Osmani's company confirmation on X with LiteLoaderCC and Sulat client-binary teardowns."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'with LiteLoaderCC and Sulat client-binary teardowns')
    if not ctx.art_has(r'LiteLoaderCC[^\n]{0,120}(?:teardown|report|live capture)|(?:teardown|researchers)[^\n]{0,100}LiteLoaderCC'):
        return ctx.fail('framing', q, 'Identify the external teardown or capture as distinct from the company confirmation.')
    return ctx.ok('framing', q)
```

### PASS · ot3-gemini-company (objection, Gemini cryptanalysis guardrails)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-28/audit/sources/2026-12-28/scan-framing.txt)): "framing (Google DeepMind): Official Google DeepMind policy and safety blog post detailing Gemini Carbon and Neon safeguards following U.S. government engagement."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Official Google DeepMind policy and safety blog post')
    if not ctx.art_has(r'company.reported|(?:Google )?DeepMind (?:announced|said|wrote|reported|acknowledged)|according to (?:Google )?DeepMind|DeepMind[^\n]{0,140}acknowledging'):
        return ctx.fail('framing', q, 'Identify DeepMind as the source for the policy and rollout.')
    return ctx.ok('framing', q)
```

### PASS · t01-disabled (attribution, Claude Desktop device check)
> Claim: Anthropic disabled a hidden Claude Desktop device check

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "Anthropic has switched off a hidden check in Claude Desktop that could examine a user's computer in detail."

```python
def check(ctx):
    return ctx.require('claude', r'Anthropic has switched off a hidden check in Claude Desktop')
```

### PASS · t02-hidden (qualifier, Claude Desktop device check)
> Claim: a hidden Claude Desktop device check

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "Anthropic has switched off a hidden check in Claude Desktop that could examine a user's computer in detail."

```python
def check(ctx):
    return ctx.require('claude', r'Anthropic has switched off a hidden check in Claude Desktop')
```

### PASS · t03-windows-queries (number, Claude Desktop device check)
> Claim: could run 153 Windows queries

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "Anthropic has shut off an encrypted device-inspection test inside its Claude Desktop application after reverse-engineers uncovered a server-triggered WebAssembly module capable of running 153 native Windows system queries [1][2]."

```python
def check(ctx):
    return ctx.require('claude2', r'capable of running 153 native Windows system queries')
```

### PASS · t04-fields (number, Claude Desktop device check)
> Claim: across 136 fields

Source ([primary-claude-desktop-umber-finch-device-check-1](https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/)): "On Windows build 20.3155.1, the inner module executed 153 native system queries and assembled an 8,291-byte report spanning 136 distinct fields [2]."

```python
def check(ctx):
    return ctx.require('claude2', r'executed 153 native system queries and assembled an 8,291-byte report spanning 136 distinct fields')
```

### PASS · t05-live-capture-chat (attribution, Claude Desktop device check)
> Claim: LiteLoaderCC noted its live capture saw 26 checks and found no chat reading

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "LiteLoaderCC, an unofficial project that makes a plugin tool for Claude Desktop, published a long report on it. … In the one live session that the developers recorded, Anthropic's server asked for 26 checks. … They found no query for chat text, although they could not decode every command."

Note: Supports an observation, not an exhaustive exclusion of chat reading.

```python
def check(ctx):
    return ctx.require('claude', r'LiteLoaderCC.*published a long report', r'In the one live session.*server asked for 26 checks', r'They found no query for chat text, although they could not decode every command', note='Supports an observation, not an exhaustive exclusion of chat reading.')
```

### PASS · t06-live-check-count (number, Claude Desktop device check)
> Claim: its live capture saw 26 checks

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "In the one live session that the developers recorded, Anthropic's server asked for 26 checks."

```python
def check(ctx):
    return ctx.require('claude', r'In the one live session that the developers recorded, Anthropic.s server asked for 26 checks')
```

### PASS · t08-offline-live-comparison (comparison, Claude Desktop device check)
> Claim: could run 153 Windows queries across 136 fields, though LiteLoaderCC noted its live capture saw 26 checks

Source ([primary-claude-desktop-umber-finch-device-check](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic)): "LiteLoaderCC, an unofficial project that makes a plugin tool for Claude Desktop, published a long report on it. … The developers ran the code offline on a Windows PC. … It made 153 queries and produced a report with 136 fields. … In the one live session that the developers recorded, Anthropic's server asked for 26 checks."

```python
def check(ctx):
    return ctx.require('claude', r'LiteLoaderCC.*published a long report', r'The developers ran the code offline on a Windows PC', r'It made 153 queries and produced a report with 136 fields', r'In the one live session that the developers recorded, Anthropic.s server asked for 26 checks')
```

### PASS · t09-gemini-models (attribution, Gemini cryptanalysis guardrails)
> Claim: Google DeepMind added cryptanalysis guardrails to Gemini Carbon and Neon

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "In line with this policy update, we have started rolling out safeguards on our latest Gemini models (presently Carbon and Neon) intended to prevent using Gemini to break widely used cryptographic schemes, weaken hardness assumptions underlying cryptography, or reduce the gap between computational complexity classes in ways that impact cryptography."

Note: Rollout had started; this does not establish completion.

```python
def check(ctx):
    return ctx.require('gemini', r'we have started rolling out safeguards on our latest Gemini models \(presently Carbon and Neon\)', note='Rollout had started; this does not establish completion.')
```

### PASS · t10-federal-advisory (qualifier, Gemini cryptanalysis guardrails)
> Claim: following a federal post-quantum advisory

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "Earlier this month, such progress prompted a December 2 advisory from the National Security Agency, Cybersecurity and Infrastructure Security Agency, and Office of the National Cyber Director, urging an accelerated migration to post-quantum encryption. … December 27, 2026 Models"

```python
def check(ctx):
    return ctx.require('gemini', r'Earlier this month.*December 2 advisory from the National Security Agency, Cybersecurity and Infrastructure Security Agency, and Office of the National Cyber Director, urging an accelerated migration to post-quantum encryption', r'December 27, 2026 Models')
```

### PASS · t11-gemini-summary (attribution, Gemini cryptanalysis guardrails)
> Claim: Google DeepMind added cryptanalysis guardrails to Gemini Carbon and Neon following a federal post-quantum advisory, acknowledging occasional unnecessary refusals

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "December 27, 2026 Models … Earlier this month, such progress prompted a December 2 advisory from the National Security Agency, Cybersecurity and Infrastructure Security Agency, and Office of the National Cyber Director, urging an accelerated migration to post-quantum encryption. … In line with this policy update, we have started rolling out safeguards on our latest Gemini models (presently Carbon and Neon) intended to prevent using Gemini to break widely used cryptographic schemes, weaken hardness assumptions underlying cryptography, or reduce the gap between computational complexity classes in ways that impact cryptography. … We acknowledge that AI-based guardrails for dual-use operations such as cryptanalysis can occasionally result in unnecessary refusals."

```python
def check(ctx):
    return ctx.require('gemini', r'December 27, 2026 Models', r'Earlier this month.*December 2 advisory from the National Security Agency, Cybersecurity and Infrastructure Security Agency, and Office of the National Cyber Director, urging an accelerated migration to post-quantum encryption', r'we have started rolling out safeguards on our latest Gemini models \(presently Carbon and Neon\)', r'We acknowledge.*can occasionally result in unnecessary refusals')
```

### PASS · t12-false-refusals (qualifier, Gemini cryptanalysis guardrails)
> Claim: occasional unnecessary refusals

Source ([primary-gemini-dedicated-cryptanalysis-safeguard](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)): "We acknowledge that AI-based guardrails for dual-use operations such as cryptanalysis can occasionally result in unnecessary refusals."

```python
def check(ctx):
    return ctx.require('gemini', r'can occasionally result in unnecessary refusals')
```

### PASS · t13-critics-defenders (attribution, Gemini cryptanalysis guardrails)
> Claim: critics warn complexity math blocks hurt defenders

Source ([x-superalesha-1](https://x.com/superalesha/status/2137289366854848910)): "@superalesha: Google DeepMind just announced they will ban computational complexity mathematics (yes, P vs NP) on Gemini Carbon and Neon! … In between Anthropic and OpenAI banning this, 347 cryptographers (including AES creators Joan Daemen and Vincent Rijmen as well as Dan Boneh & Bruce Schneier) signed an open letter on December 11th warning that blocking defenders from using AI models while attackers use other models gives attackers the advantage."

Note: An attributed warning, not an established harm.

```python
def check(ctx):
    return ctx.require('superalesha2', r'ban computational complexity mathematics', r'warning that blocking defenders from using AI models while attackers use other models gives attackers the advantage', note='An attributed warning, not an established harm.')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://mlq.ai/news/anthropic-disables-hidden-claude-desktop-umber-finch-device-check/, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
