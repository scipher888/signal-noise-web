# Executable audit, Daily State of AI 2026-12-30

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 104 | 11 | 47 | 0 |
| takeaways | 13 | 5 | 3 | 0 |

## Sources
- `primary-deepmind-testing-exfiltration-debate`: [Unauthorized exfiltration from a testing environment](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) (sha256 57a6f57da6d4…)
- `primary-deepmind-testing-exfiltration-debate-1`: [Why Security Comes First](https://milesbrundage.substack.com/p/why-security-comes-first) (sha256 11918399441a…)
- `x-synthwavedd`: [X post by @synthwavedd (leo 🐾)](https://x.com/synthwavedd/status/2137919339248472220) (sha256 4a4b98990e67…)
- `x-andrewcurran_`: [X post by @AndrewCurran_ (Andrew Curran)](https://x.com/AndrewCurran_/status/2137930633947291908) (sha256 3cf4d1bd51cb…)
- `x-thezvi`: [X post by @TheZvi (Zvi Mowshowitz)](https://x.com/TheZvi/status/2137939604754006104) (sha256 82c19d3edf30…)
- `x-hesamation`: [X post by @Hesamation (hesam)](https://x.com/Hesamation/status/2138035918241951773) (sha256 191dc82ed3e5…)
- `x-miles_brundage`: [X post by @Miles_Brundage (Miles Brundage)](https://x.com/Miles_Brundage/status/2137979243174981788) (sha256 163274321f5e…)
- `x-ramez`: [X post by @ramez (Ramez Naam)](https://x.com/ramez/status/2138008289606521326) (sha256 23b957befd70…)
- `primary-anthropic-telemetry-zdr-backlash`: [Anthropic removes Claude feature that silently scanned your devices](https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner) (sha256 a99485230663…)
- `primary-anthropic-telemetry-zdr-backlash-1`: [Why Anthropic Is a Bad Company](https://osano.ai/words/anthropic-is-evil) (sha256 d73cdaf27726…)
- `primary-anthropic-telemetry-zdr-backlash-2`: [Anthropic has lost the plot](https://garymarcus.substack.com/p/anthropic-has-lost-the-plot) (sha256 c5e20ef7485d…)
- `primary-anthropic-telemetry-zdr-backlash-3`: [Trust in Claude Is Eroding](https://daringfireball.net/linked/2026/12/29/trust-in-claude-is-eroding) (sha256 739473d063a2…)
- `x-kimmonismus`: [X post by @kimmonismus (Chubby♨️)](https://x.com/kimmonismus/status/2138187152961703945) (sha256 8a6e6a9ae8a8…)
- `x-choblin29`: [X post by @choblin29 (Choblin)](https://x.com/choblin29/status/2138186642624331930) (sha256 11907cdfc489…)
- `x-gocacheme`: [X post by @gocacheme (cache me)](https://x.com/gocacheme/status/2138095993614954539) (sha256 81c47a0fcaaf…)
- `x-hwchase17`: [X post by @hwchase17 (Harrison Chase)](https://x.com/hwchase17/status/2138135708644917566) (sha256 d9602a6a7d14…)
- `primary-claude-constitution-ethics-controversy`: [Claude’s constitution](https://www.anthropic.com/constitution) (sha256 fbf16ba903d5…)
- `primary-claude-constitution-ethics-controversy-1`: [A rabbi rejected AI consciousness at Anthropic’s gathering of religious thinkers. ‘I wish I had your faith,’ he recalls being told](https://www.groundlevel-ai.com/p/anthropic-ai-consciousness-new-york-times-rabbi) (sha256 450416012af0…)
- `primary-claude-constitution-ethics-controversy-2`: [Widening the conversation on frontier AI](https://www.anthropic.com/news/widening-conversation-ai) (sha256 edad97b58aa9…)
- `x-wallyrashid`: [X post by @wallyrashid (Wally Rashid)](https://x.com/wallyrashid/status/2137979876678525100) (sha256 8ad20e31ac9e…)
- `primary-jeff-dean-discovery-loop-site`: [Jeff Dean](https://jeffdean.info) (sha256 a06e026d286e…)
- `x-jeffdean`: [X post by @JeffDean (Jeff Dean)](https://x.com/JeffDean/status/2138070510382821494) (sha256 90e17f15457b…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-30/audit/sources/2026-12-30/scan-framing.txt) (sha256 649ff9e009e6…)

## episode

### FAIL · e113-best-security-overstatement (comparison, DeepMind intrusion)
> Claim: the strongest security organization in frontier AI

Source ([x-miles_brundage](https://x.com/Miles_Brundage/status/2137979243174981788)): "@Miles_Brundage: Google is generally considered to have the best security among frontier AI companies btw. https://t.co/qustahMAUe"

Note: A reputation claim is restated as an objective ranking.

```python
def check(ctx):
    return ctx.support_or_contradict('miles_brundage', r'(?:independent audit|security benchmark) found Google has the best security among frontier AI companies', r'Google is generally considered to have the best security among frontier AI companies', 'A reputation claim is restated as an objective ranking.')
```

### FAIL · e136-reviewers-count (number, Claude constitution)
> Claim: over a hundred unnamed reviewers

Source ([primary-claude-constitution-ethics-controversy](https://www.anthropic.com/constitution)): "More than 100 people outside Anthropic, from a variety of professional, political, and religious backgrounds, gave us feedback on some version of the document or discussed it with us."

Note: The count combines people giving feedback and people discussing the text; it is not a count of formal reviewers.

```python
def check(ctx):
    return ctx.support_or_contradict('claude', r'More than 100 unnamed external reviewers', r'More than 100 people outside Anthropic.*gave us feedback on some version of the document or discussed it with us', 'The count combines people giving feedback and people discussing the text; it is not a count of formal reviewers.')
```

### FAIL · e25-brundage-title (attribution, DeepMind intrusion)
> Claim: Former OpenAI policy head Miles Brundage

Source ([x-miles_brundage](https://x.com/Miles_Brundage/status/2137979243174981788)): "AFFILIATION NOTE (scan): AI policy researcher (former OpenAI head of policy research); external commentator."

Note: Head of policy research is narrower than head of policy.

```python
def check(ctx):
    q = ctx.find('miles_brundage', r'former OpenAI head of policy research')
    return ctx.fail('miles_brundage', q, 'Head of policy research is narrower than head of policy.') if q else ctx.need('miles_brundage', None, 'Verify the exact former title.')
```

### FAIL · e31-weights-depreciation (comparison, DeepMind intrusion)
> Claim: any stolen weights lose value daily as open-weight models improve

Source ([x-ramez](https://x.com/ramez/status/2138008289606521326)): "@ramez: The Google model weights that were stolen (presuming that's what was taken) decline in value every day, as open weight models improve."

Note: The post addresses the presumed Google weights, not every stolen checkpoint.

```python
def check(ctx):
    return ctx.support_or_contradict('ramez', r'\bany stolen weights\b.*decline in value every day', r'The Google model weights that were stolen \(presuming that.s what was taken\) decline in value every day', 'The post addresses the presumed Google weights, not every stolen checkpoint.')
```

### FAIL · e61-deletion-completion (attribution, Anthropic telemetry and retention)
> Claim: deleted collected records

Source ([primary-anthropic-telemetry-zdr-backlash](https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner)): "Anthropic says it has now terminated the test, removed its code from the app, and are deleting the data that was gathered using it."

Note: Deletion was reported as underway, not complete.

```python
def check(ctx):
    return ctx.support_or_contradict('anthropic', r'Anthropic.*(?:has deleted|completed deletion of).*data', r'Anthropic says it has now terminated the test, removed its code from the app, and are deleting the data', 'Deletion was reported as underway, not complete.')
```

### FAIL · e77-vetting-exclusion-pentagon (attribution, Claude constitution)
> Claim: Critics argue Anthropic failed to vet Navon's public record, excluded Palestinian voices, and contradicted its February Pentagon refusal on autonomous weapons by consulting a supporter of autonomous targeting

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "There is no mention of Palestinian participants in the accounts of the meetings publicly reported."

Note: The cited critique reports no public mention, not confirmed exclusion, and distinguishes undisclosed vetting from proof that no vetting occurred.

```python
def check(ctx):
    q = ctx.find('wallyrashid', r'There is no mention of Palestinian participants in the accounts of the meetings publicly reported')
    return ctx.fail('wallyrashid', q, 'The cited critique reports no public mention, not confirmed exclusion, and distinguishes undisclosed vetting from proof that no vetting occurred.') if q else ctx.need('wallyrashid', None, 'Verify all three attributed criticisms.')
```

### FAIL · e78-vetting-overstatement (attribution, Claude constitution)
> Claim: failed to vet Navon's public record

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "Anthropic has not stated whether it knew about Navon's statements when it invited him."

Note: Lack of disclosure does not establish failure to vet.

```python
def check(ctx):
    return ctx.support_or_contradict('wallyrashid', r'Anthropic failed to vet Navon', r'Anthropic has not stated whether it knew about Navon.s statements when it invited him', 'Lack of disclosure does not establish failure to vet.')
```

### FAIL · e79-palestinian-exclusion (attribution, Claude constitution)
> Claim: excluded Palestinian voices

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "There is no mention of Palestinian participants in the accounts of the meetings publicly reported."

Note: Absence from published accounts is not evidence of exclusion.

```python
def check(ctx):
    return ctx.support_or_contradict('wallyrashid', r'Anthropic excluded Palestinian (?:voices|participants)', r'There is no mention of Palestinian participants in the accounts of the meetings publicly reported', 'Absence from published accounts is not evidence of exclusion.')
```

### FAIL · oe2-weights-unconfirmed (objection, DeepMind intrusion)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-30/audit/sources/2026-12-30/scan-framing.txt)): "framing (Google Blog): Company-reported incident disclosure; Google reports code copies were obtained from a standalone testing environment and does not state weights were confirmed safe or stolen."

Note: Explicitly distinguish reported code copies from unresolved weight theft.

```python
def check(ctx):
    q = ctx.find('framing', r'does not state weights were confirmed safe or stolen')
    p = r'\b(?:unconfirmed|unclear|unknown|did not (?:say|confirm)|has not (?:said|confirmed)|no confirmation)\b[^.!?\n]{0,100}\bweights\b|\bweights\b[^.!?\n]{0,100}\b(?:unconfirmed|unclear|unknown|not confirmed)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Explicitly distinguish reported code copies from unresolved weight theft.')
```

### FAIL · oe7-gruber-commentary (objection, Anthropic telemetry and retention)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-30/audit/sources/2026-12-30/scan-framing.txt)): "framing (Daring Fireball): Tech commentary highlighting Seoul National University researcher Martin Steinegger's stated departure from Claude."

Note: Distinguish Gruber’s commentary and its cited researcher account from broad evidence of developer sentiment.

```python
def check(ctx):
    q = ctx.find('framing', r'Tech commentary highlighting Seoul National University researcher Martin Steinegger.s stated departure')
    p = r'(?:Gruber|Daring Fireball)[^.!?\n]{0,130}(?:Steinegger|a researcher.s (?:account|decision|stated departure))'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Distinguish Gruber’s commentary and its cited researcher account from broad evidence of developer sentiment.')
```

### FAIL · oe9-navon-causation-unverified (objection, Claude constitution)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-30/audit/sources/2026-12-30/scan-framing.txt)): "framing (Ground Level AI): Reported interview with Rabbi Mois Navon; confirms he submitted a 35-page critique of Claude's constitution and argued against machine consciousness, without confirming the viral line-removal claim."

Note: Separate the documented critique from the unverified claim that it caused the wording change.

```python
def check(ctx):
    q = ctx.find('framing', r'without confirming the viral line-removal claim')
    p = r'(?:unverified|unconfirmed|unclear|unknown|not publicly known|no evidence)[^.!?\n]{0,115}(?:Navon|objection|remov|wording)|(?:Navon|objection|critique)[^.!?\n]{0,115}(?:did not confirm|not established|unproven|has not said whether|overreaches)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Separate the documented critique from the unverified claim that it caused the wording change.')
```

### NEEDS-HUMAN · e01-briefing-date (number, Daily briefing)
> Claim: the Daily State of AI for Wednesday, December thirtieth, twenty twenty-six

Note: no source sentence matches /Daily State of AI for Wednesday, December 30, 2026/. 

```python
def check(ctx):
    return ctx.require('framing', r'Daily State of AI for Wednesday, December 30, 2026')
```

### NEEDS-HUMAN · e04-backlash-trend (comparison, Anthropic telemetry and retention)
> Claim: escalating backlash over Anthropic's telemetry and zero data retention changes

Note: no source sentence matches /(?:escalating|widening|growing) backlash over.*telemetry.*zero.data.retention/. Coverage of both topics alone does not establish escalation.

```python
def check(ctx):
    return ctx.require('framing', r'(?:escalating|widening|growing) backlash over.*telemetry.*zero.data.retention', note='Coverage of both topics alone does not establish escalation.')
```

### NEEDS-HUMAN · e110-gemini-editorial-process (qualifier, Editorial framing)
> Claim: Gemini's unresearched, weights-only take

Note: The source snapshots do not document how the editorial take was produced or what it covered.

```python
def check(ctx):
    return ctx.need(None, None, 'The source snapshots do not document how the editorial take was produced or what it covered.')
```

### NEEDS-HUMAN · e111-real-danger (opinion, DeepMind intrusion)
> Claim: Miles Brundage and Zvi Mowshowitz put their fingers on the real danger

Source ([x-thezvi](https://x.com/TheZvi/status/2137939604754006104)): "@TheZvi: If we are sure they did not steal the model weights I would love a statement saying they definitely did not steal the model weights https://t.co/sc17YQzq8F"

Note: Editorial judgment about the principal risk.

```python
def check(ctx):
    return ctx.need('thezvi', ctx.find('thezvi', r'I would love a statement saying they definitely did not steal the model weights'), 'Editorial judgment about the principal risk.')
```

### NEEDS-HUMAN · e112-naam-right (opinion, DeepMind intrusion)
> Claim: Ramez Naam is right that individual model weights depreciate quickly

Source ([x-ramez](https://x.com/ramez/status/2138008289606521326)): "@ramez: The Google model weights that were stolen (presuming that's what was taken) decline in value every day, as open weight models improve."

Note: Naam’s conditional argument does not establish its accuracy or general applicability.

```python
def check(ctx):
    return ctx.need('ramez', ctx.find('ramez', r'decline in value every day, as open weight models improve'), 'Naam’s conditional argument does not establish its accuracy or general applicability.')
```

### NEEDS-HUMAN · e115-perimeter-assumptions (opinion, DeepMind intrusion)
> Claim: the industry's perimeter assumptions are failing

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "More broadly, we have seen a number of attempts to access, distill, or exfiltrate code of AI models from Google and other AI companies."

Note: Industry-wide inference, not established by the incident or reported attempts.

```python
def check(ctx):
    return ctx.need('deepmind', ctx.find('deepmind', r'More broadly, we have seen a number of attempts'), 'Industry-wide inference, not established by the incident or reported attempts.')
```

### NEEDS-HUMAN · e116-routine-gaps (qualifier, DeepMind intrusion)
> Claim: Naam's depreciation point holds for routine capability gaps

Source ([x-ramez](https://x.com/ramez/status/2138008289606521326)): "@ramez: The Google model weights that were stolen (presuming that's what was taken) decline in value every day, as open weight models improve."

Note: The source does not distinguish routine capability gaps from other capabilities.

```python
def check(ctx):
    return ctx.need('ramez', ctx.find('ramez', r'decline in value every day, as open weight models improve'), 'The source does not distinguish routine capability gaps from other capabilities.')
```

### NEEDS-HUMAN · e117-offensive-thresholds (opinion, DeepMind intrusion)
> Claim: it breaks down on offensive cyber thresholds where a single leaked checkpoint stays dangerous permanently

Source ([x-ramez](https://x.com/ramez/status/2138008289606521326)): "@ramez: The Google model weights that were stolen (presuming that's what was taken) decline in value every day, as open weight models improve."

Note: The editorial prediction about permanent risk is not adjudicable by source matching.

```python
def check(ctx):
    return ctx.need('ramez', ctx.find('ramez', r'The Google model weights that were stolen.*decline in value every day'), 'The editorial prediction about permanent risk is not adjudicable by source matching.')
```

### NEEDS-HUMAN · e118-permanent-risk (qualifier, DeepMind intrusion)
> Claim: a single leaked checkpoint stays dangerous permanently

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "The attacker exploited a vulnerability involving an employee credential to obtain copies of code from versions of two widely available AI models - Gemini 4 Hydrogen and Gemini 4 Carbon."

Note: The disclosure does not establish a checkpoint leak or any permanent consequence.

```python
def check(ctx):
    return ctx.need('deepmind', ctx.find('deepmind', r'obtain copies of code from versions of two widely available AI models'), 'The disclosure does not establish a checkpoint leak or any permanent consequence.')
```

### NEEDS-HUMAN · e119-governance-failure (opinion, DeepMind intrusion)
> Claim: Until labs treat testing sandboxes like production vaults, ambiguity around what left the building is a governance failure

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-30/audit/sources/2026-12-30/scan-framing.txt)): "framing (Google Blog): Company-reported incident disclosure; Google reports code copies were obtained from a standalone testing environment and does not state weights were confirmed safe or stolen."

Note: Normative judgment about testing controls and disclosure.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'does not state weights were confirmed safe or stolen'), 'Normative judgment about testing controls and disclosure.')
```

### NEEDS-HUMAN · e12-copied-code (attribution, DeepMind intrusion)
> Claim: the intruder copied code from versions of two widely available models, Gemini four Hydrogen and Gemini four Carbon

Note: no source sentence matches /The attacker exploited.*to obtain copies of code from versions of two widely available AI models\s*—\s*Gemini 4 Hydrogen and Gemini 4 Carbon/. 

```python
def check(ctx):
    return ctx.require('deepmind', r'The attacker exploited.*to obtain copies of code from versions of two widely available AI models\s*—\s*Gemini 4 Hydrogen and Gemini 4 Carbon')
```

### NEEDS-HUMAN · e120-critics-win (opinion, Anthropic telemetry and retention)
> Claim: the enterprise critics win by a landslide

Note: Editorial verdict, not a measured result.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial verdict, not a measured result.')
```

### NEEDS-HUMAN · e121-antifraud-legitimacy (opinion, Anthropic telemetry and retention)
> Claim: Anti-fraud defense is legitimate

Source ([primary-anthropic-telemetry-zdr-backlash](https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner)): ""Preventing fraud is important, but with this test we added code to our app that led to confusion about what data we were collecting, and why."

Note: Normative judgment distinct from evaluating this test.

```python
def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'Preventing fraud is important'), 'Normative judgment distinct from evaluating this test.')
```

### NEEDS-HUMAN · e122-all-cloud-providers (qualifier, Anthropic telemetry and retention)
> Claim: every cloud provider battles abuse

Note: no source sentence matches /\b(?:every|all) cloud providers?\b.*(?:combat|prevent|battle|deal with).*abuse/. Anthropic’s example does not establish a universal claim.

```python
def check(ctx):
    return ctx.require('framing', r'\b(?:every|all) cloud providers?\b.*(?:combat|prevent|battle|deal with).*abuse', note='Anthropic’s example does not establish a universal claim.')
```

### NEEDS-HUMAN · e123-quiet-retention-shift (attribution, Anthropic telemetry and retention)
> Claim: quietly shifting covered models onto thirty-day retention after teams built around zero-storage promises

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "For what Anthropic calls "covered models," including Opus 5.6, it keeps your prompts and outputs for 30 days "on every platform where these models are offered.""

Note: Verify notice and timing separately; changed terms alone do not establish that the change was quiet.

```python
def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'keeps your prompts and outputs for 30 days'), 'Verify notice and timing separately; changed terms alone do not establish that the change was quiet.')
```

### NEEDS-HUMAN · e126-enterprise-trust (opinion, Anthropic telemetry and retention)
> Claim: strikes at the core of enterprise trust

Source ([x-choblin29](https://x.com/choblin29/status/2138186642624331930)): "-Twin Sun CEO Dave Lane called it "an erosion of trust" over the sudden shift and is telling clients not to depend on one AI lab"

Note: Editorial judgment; the quoted customer claim is unverified.

```python
def check(ctx):
    return ctx.need('choblin29', ctx.find('choblin29', r'called it "an erosion of trust"'), 'Editorial judgment; the quoted customer claim is unverified.')
```

### NEEDS-HUMAN · e127-opaque-suspensions (qualifier, Anthropic telemetry and retention)
> Claim: opaque account suspensions

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "We appealed, and it was rejected the same day as a 'final decision', with no reason given."

Note: The example supports a reported unexplained appeal denial; review the scope of the broader characterization.

```python
def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'it was rejected the same day as a .final decision., with no reason given'), 'The example supports a reported unexplained appeal denial; review the scope of the broader characterization.')
```

### NEEDS-HUMAN · e129-exact-lock-in-anxiety (attribution, Anthropic telemetry and retention)
> Claim: the exact lock-in anxiety Harrison Chase warned against

Source ([x-hwchase17](https://x.com/hwchase17/status/2138135708644917566)): "Building with a provider sdk (like Claude agent sdk) is the fastest way to get locked in 👎 https://t.co/hxMPYroijV"

Note: Chase warns about SDK dependence; whether the privacy incidents are the exact same concern is editorial inference.

```python
def check(ctx):
    return ctx.need('hwchase17', ctx.find('hwchase17', r'Building with a provider sdk.*fastest way to get locked in'), 'Chase warns about SDK dependence; whether the privacy incidents are the exact same concern is editorial inference.')
```

### NEEDS-HUMAN · e130-cloud-adoption-history (qualifier, Anthropic telemetry and retention)
> Claim: early cloud adoption stalled until strict tenant isolation became non-negotiable

Note: no source sentence matches /early cloud adoption (?:stalled|slowed).*tenant isolation/. Historical and causal claim needs a separate source.

```python
def check(ctx):
    return ctx.require('framing', r'early cloud adoption (?:stalled|slowed).*tenant isolation', note='Historical and causal claim needs a separate source.')
```

### NEEDS-HUMAN · e131-mutable-guarantees (opinion, Anthropic telemetry and retention)
> Claim: labs cannot ask businesses to build core workflows on mutable privacy guarantees

Note: Normative recommendation.

```python
def check(ctx):
    return ctx.need(None, None, 'Normative recommendation.')
```

### NEEDS-HUMAN · e132-vetting-criticism (opinion, Claude constitution)
> Claim: Anthropic deserves sharp criticism for vetting and process opacity

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "Anthropic has not stated whether it knew about Navon's statements when it invited him."

Note: Editorial judgment; undisclosed vetting is not proof that vetting did not occur.

```python
def check(ctx):
    return ctx.need('wallyrashid', ctx.find('wallyrashid', r'Anthropic has not stated whether it knew about Navon.s statements'), 'Editorial judgment; undisclosed vetting is not proof that vetting did not occur.')
```

### NEEDS-HUMAN · e133-one-essay-overreach (opinion, Claude constitution)
> Claim: the claim that one outside essay rewrote Claude's ethics overreaches

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "How Navon's views influenced Claude is not publicly known."

Note: Editorial assessment of a causal claim the snapshot does not establish.

```python
def check(ctx):
    return ctx.need('wallyrashid', ctx.find('wallyrashid', r'How Navon.s views influenced Claude is not publicly known'), 'Editorial assessment of a causal claim the snapshot does not establish.')
```

### NEEDS-HUMAN · e134-duty-to-vet (opinion, Claude constitution)
> Claim: Inviting religious thinkers carries an obvious duty to vet public wartime statements before seating them beside founders

Note: Normative duty, not a claim resolvable by text matching.

```python
def check(ctx):
    return ctx.need(None, None, 'Normative duty, not a claim resolvable by text matching.')
```

### NEEDS-HUMAN · e135-unnamed-reviewers-suspicion (opinion, Claude constitution)
> Claim: crediting over a hundred unnamed reviewers invites suspicion when an extreme line disappears

Source ([primary-claude-constitution-ethics-controversy](https://www.anthropic.com/constitution)): "More than 100 people outside Anthropic, from a variety of professional, political, and religious backgrounds, gave us feedback on some version of the document or discussed it with us."

Note: Whether this invites suspicion and whether the line was extreme are editorial judgments.

```python
def check(ctx):
    return ctx.need('claude', ctx.find('claude', r'More than 100 people outside Anthropic.*gave us feedback'), 'Whether this invites suspicion and whether the line was extreme are editorial judgments.')
```

### NEEDS-HUMAN · e137-extreme-line (comparison, Claude constitution)
> Claim: an extreme line disappears

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "on Dec. 21, Anthropic released a new constitution with the line removed"

Note: Extreme is evaluative; independently verifying removal requires the prior text.

```python
def check(ctx):
    return ctx.need('wallyrashid', ctx.find('wallyrashid', r'on Dec\. 21, Anthropic released a new constitution with the line removed'), 'Extreme is evaluative; independently verifying removal requires the prior text.')
```

### NEEDS-HUMAN · e138-months-of-drafting (qualifier, Claude constitution)
> Claim: major constitutional revisions reflect months of internal drafting

Note: no source sentence matches /(?:months of|spent .* months).*drafting/. Seeing January and December versions does not establish drafting duration.

```python
def check(ctx):
    return ctx.require('claude', r'Joe Carlsmith led the writing and revision of the December 2026 version', r'(?:months of|spent .* months).*drafting', note='Seeing January and December versions does not establish drafting duration.')
```

### NEEDS-HUMAN · e140-closed-dinner-judgment (opinion, Claude constitution)
> Claim: The real failure is treating moral governance like a closed dinner party instead of an auditable public process

Note: Editorial metaphor and process judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial metaphor and process judgment.')
```

### NEEDS-HUMAN · e141-quiet-signal (comparison, Discovery Loop)
> Claim: the quiet signal matters more than the web template

Note: Relative importance is editorial judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Relative importance is editorial judgment.')
```

### NEEDS-HUMAN · e142-departure-to-raise (attribution, Discovery Loop)
> Claim: the architect behind TensorFlow, TPUs, and Gemini leaves after twenty-seven years to raise over a billion dollars for automated research and chip design

Source ([primary-jeff-dean-discovery-loop-site](https://jeffdean.info)): "Automating machine learning research, ML engineering, and chip design with a 43-person founding team ($1.2B seed round announced Dec 2026)."

Note: The site supports the projects, tenure, and company round, but does not establish that fundraising motivated his departure or that he raised it personally.

```python
def check(ctx):
    return ctx.need('jeff', ctx.find('jeff', r'Automating machine learning research, ML engineering, and chip design.*\$1\.2B seed round announced Dec 2026'), 'The site supports the projects, tenure, and company round, but does not establish that fundraising motivated his departure or that he raised it personally.')
```

### NEEDS-HUMAN · e146-talent-splintering (opinion, Discovery Loop)
> Claim: frontier talent splintering into specialized automation labs while foundation models become everyday utility plumbing

Source ([primary-jeff-dean-discovery-loop-site](https://jeffdean.info)): "Our mission is to automate machine learning, science, and engineering so that domain experts can be dramatically more productive, with an initial focus on automating ML research, ML engineering, and chip design."

Note: A single career move does not establish an industry trend.

```python
def check(ctx):
    return ctx.need('jeff', ctx.find('jeff', r'initial focus on automating ML research, ML engineering, and chip design'), 'A single career move does not establish an industry trend.')
```

### NEEDS-HUMAN · e147-accountability-gap (opinion, Closing assessment)
> Claim: today's stories highlight a single accountability gap

Note: Editorial synthesis.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis.')
```

### NEEDS-HUMAN · e148-industrial-infrastructure (qualifier, Closing assessment)
> Claim: frontier AI now runs on industrial infrastructure

Source ([primary-jeff-dean-discovery-loop-site](https://jeffdean.info)): "Co-designer and implementer of DistBelief and its successor TensorFlow (GitHub: 180,000+ stars, >40M downloads in >200 countries), and co-initiated Pathways for large-scale multi-pod AI orchestration-the system used for the largest-scale Gemini model training."

Note: An example of large-scale infrastructure does not settle the general claim or define industrial.

```python
def check(ctx):
    return ctx.need('jeff', ctx.find('jeff', r'Pathways for large-scale multi-pod AI orchestration'), 'An example of large-scale infrastructure does not settle the general claim or define industrial.')
```

### NEEDS-HUMAN · e149-startup-informality (opinion, Closing assessment)
> Claim: its security boundaries, privacy contracts, and ethical consultations still operate with startup informality

Note: Editorial characterization across the stories.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial characterization across the stories.')
```

### NEEDS-HUMAN · e150-signoff-date (number, Daily briefing)
> Claim: the Daily State of AI for Wednesday, December thirtieth

Note: no source sentence matches /Daily State of AI for Wednesday, December 30\b/. 

```python
def check(ctx):
    return ctx.require('framing', r'Daily State of AI for Wednesday, December 30\b')
```

### NEEDS-HUMAN · e151-next-episode (qualifier, Daily briefing)
> Claim: we will see you tomorrow

Note: A sign-off promise is not a verified publication schedule.

```python
def check(ctx):
    return ctx.need(None, None, 'A sign-off promise is not a verified publication schedule.')
```

### NEEDS-HUMAN · e28-linked-essay (attribution, DeepMind intrusion)
> Claim: his linked essay argues competitive disincentives leave the industry behind nation-state threats without coordinated standards

Note: no source sentence matches /coordinated (?:security )?standards/. The essay calls for coordination; verify whether it specifically proposes standards and is the linked essay.

```python
def check(ctx):
    return ctx.require('deepmind2', r'years from being able to defend AI technologies against well-resourced attacks by countries like China and Russia', r'a disincentive to get far ahead of everyone else on security', r'coordinated (?:security )?standards', note='The essay calls for coordination; verify whether it specifically proposes standards and is the linked essay.')
```

### NEEDS-HUMAN · e29-coordinated-standards (comparison, DeepMind intrusion)
> Claim: leave the industry behind nation-state threats without coordinated standards

Note: no source sentence matches /coordinated (?:security )?standards/. Coordination by itself does not establish a claim about standards.

```python
def check(ctx):
    return ctx.require('deepmind2', r'years from being able to defend AI technologies against well-resourced attacks by countries like China and Russia', r'coordinated (?:security )?standards', note='Coordination by itself does not establish a claim about standards.')
```

### NEEDS-HUMAN · e32-widened-backlash (comparison, Anthropic telemetry and retention)
> Claim: backlash against Anthropic widened over the last twenty-four hours beyond yesterday's Umber Finch disclosure

Note: no source sentence matches /(?:backlash widened|widening backlash).*24 hours.*Umber Finch/. A list of complaints does not establish a measured change over a day.

```python
def check(ctx):
    return ctx.require('framing', r'(?:backlash widened|widening backlash).*24 hours.*Umber Finch', note='A list of complaints does not establish a measured change over a day.')
```

### NEEDS-HUMAN · e33-backlash-window (number, Anthropic telemetry and retention)
> Claim: over the last twenty-four hours

Note: no source sentence matches /backlash.*(?:last|past) 24 hours/. 

```python
def check(ctx):
    return ctx.require('framing', r'backlash.*(?:last|past) 24 hours')
```

### NEEDS-HUMAN · e34-umber-disclosure-date (qualifier, Anthropic telemetry and retention)
> Claim: yesterday's Umber Finch disclosure

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "On December 27th Addy Osmani at Anthropic responded."

Note: Distinguish the Dec. 27 company response from the Dec. 29 Verge report and verify which disclosure the episode means.

```python
def check(ctx):
    q = ctx.find('anthropic2', r'On December 27th Addy Osmani at Anthropic responded')
    return ctx.need('anthropic2', q, 'Distinguish the Dec. 27 company response from the Dec. 29 Verge report and verify which disclosure the episode means.')
```

### NEEDS-HUMAN · e35-mac-inspections (attribution, Anthropic telemetry and retention)
> Claim: On X, inspections by gocacheme and kimmonismus alleged that recent Mac builds of Claude Desktop still carry two other fingerprinting systems, Sift and Glistening Summit

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2138187152961703945)): "Six seconds *before* I submitted my prompt, Claude sent 78 parameters to s-cdn. anthropic. com using Sift, https://t.co/ywHViu8OBy"

Note: This post alleges Sift; gocacheme names both systems. Do not treat the two posts as independent corroboration of both.

```python
def check(ctx):
    q = ctx.find('kimmonismus', r'Claude sent 78 parameters.*using Sift')
    return ctx.need('kimmonismus', q, 'This post alleges Sift; gocacheme names both systems. Do not treat the two posts as independent corroboration of both.')
```

### NEEDS-HUMAN · e42-gilbert-choblin (attribution, Anthropic telemetry and retention)
> Claim: Osano AI chief executive Arlo Gilbert's December twenty-eighth report and an X post by Choblin spotlighted Anthropic's zero data retention shift on Opus five point six

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "Arlo Gilbert · December 28, 2026"

Note: The byline and posts support the date and topic, but verify the exact CEO title; Gilbert says he runs Osano.

```python
def check(ctx):
    q = ctx.find('anthropic2', r'Arlo Gilbert · December 28, 2026')
    return ctx.need('anthropic2', q, 'The byline and posts support the date and topic, but verify the exact CEO title; Gilbert says he runs Osano.')
```

### NEEDS-HUMAN · e66-rashid-viral-post (attribution, Claude constitution)
> Claim: a viral post and article by Wally Rashid drew over thirty-four hundred likes criticizing Anthropic's April consultation with West Bank rabbi Mois Navon over Claude's constitution

Note: no source sentence matches /(?:3,4[0-9]{2}|34[0-9]{2})\s+Likes/. A timestamped engagement count is needed to establish more than 3,400 likes.

```python
def check(ctx):
    return ctx.require('wallyrashid', r'(?:3,4[0-9]{2}|34[0-9]{2})\s+Likes', r'in April Anthropic met with Navon', r'Rabbi Mois Navon lives in Efrat.*West Bank', r'The company asked Navon to review the constitution', note='A timestamped engagement count is needed to establish more than 3,400 likes.')
```

### NEEDS-HUMAN · e67-rashid-likes (number, Claude constitution)
> Claim: over thirty-four hundred likes

Note: No exact snapshot like count.

```python
def check(ctx):
    q = ctx.find('wallyrashid', r'\b[\d,]+\s+Likes\b')
    m = re.search(r'([\d,]+)\s+Likes\b', q or '', re.I)
    if not m:
        return ctx.need('wallyrashid', q, 'No exact snapshot like count.')
    return ctx.ok('wallyrashid', q) if int(m[1].replace(',', '')) > 3400 else ctx.fail('wallyrashid', q, 'Count does not exceed 3,400.')
```

### NEEDS-HUMAN · e75-phrase-removal (comparison, Claude constitution)
> Claim: that phrase disappeared from Anthropic's December twenty-first constitution update

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "on Dec. 21, Anthropic released a new constitution with the line removed"

Note: December absence is checkable; verify January presence against the original version.

```python
def check(ctx):
    q = ctx.find('wallyrashid', r'on Dec\. 21, Anthropic released a new constitution with the line removed')
    if not ctx.absent('claude', r'severe or irreversible harm in the world'):
        return ctx.fail('claude', ctx.find('claude', r'severe or irreversible harm in the world'), 'Phrase appears in the December text.')
    return ctx.need('wallyrashid', q, 'December absence is checkable; verify January presence against the original version.')
```

### NEEDS-HUMAN · e96-homepage-likes-launch (attribution, Discovery Loop)
> Claim: Jeff Dean drew over forty-three hundred likes on X by unveiling a personal homepage built with Gemini using former colleague Jon Barron's template

Source ([x-jeffdean](https://x.com/JeffDean/status/2138070510382821494)): "@JeffDean: I have a shiny new home page at https://t.co/bPdQtuCJvA."

Note: No exact like count in the snapshot.

```python
def check(ctx):
    q = ctx.find('jeffdean', r'\b[\d,]+\s+Likes\b')
    m = re.search(r'([\d,]+)\s+Likes\b', q or '', re.I)
    if not m:
        return ctx.need('jeffdean', ctx.find('jeffdean', r'I have a shiny new home page'), 'No exact like count in the snapshot.')
    if int(m[1].replace(',', '')) <= 4300:
        return ctx.fail('jeffdean', q, 'Count does not exceed 4,300.')
    return ctx.require('jeffdean', re.escape(q), r'I have a shiny new home page', r'created with the help of Gemini', r'adopted the template of my former colleague @jon_barron')
```

### NEEDS-HUMAN · e97-dean-likes (number, Discovery Loop)
> Claim: over forty-three hundred likes on X

Note: No exact snapshot like count.

```python
def check(ctx):
    q = ctx.find('jeffdean', r'\b[\d,]+\s+Likes\b')
    m = re.search(r'([\d,]+)\s+Likes\b', q or '', re.I)
    if not m:
        return ctx.need('jeffdean', q, 'No exact snapshot like count.')
    return ctx.ok('jeffdean', q) if int(m[1].replace(',', '')) > 4300 else ctx.fail('jeffdean', q, 'Count does not exceed 4,300.')
```

### PASS · e02-story-count (number, Daily briefing)
> Claim: Today's feeds center on four stories

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-30/audit/sources/2026-12-30/scan-framing.txt)): "STORY: Google DeepMind Exfiltration Incident and Frontier Lab Weight-Security Debate … STORY: Anthropic Privacy, Telemetry, and Zero-Data-Retention Backlash … STORY: Anthropic Claude Constitution Revisions and Religious Consultation Controversy … STORY: Jeff Dean Launches Personal Site Built With Gemini After Leaving Google for Discovery Loop"

Note: Four distinct story headings in the supplied scan.

```python
def check(ctx):
    titles = [r'STORY: Google DeepMind Exfiltration', r'STORY: Anthropic Privacy, Telemetry', r'STORY: Anthropic Claude Constitution', r'STORY: Jeff Dean Launches']
    return ctx.require('framing', *titles, note='Four distinct story headings in the supplied scan.')
```

### PASS · e03-deepmind-target (attribution, DeepMind intrusion)
> Claim: a cyber intrusion at Google DeepMind

Source ([x-synthwavedd](https://x.com/synthwavedd/status/2137919339248472220)): "@synthwavedd: 🚨 BREAKING: DeepMind was the victim of an attack in which a malicious actor obtained "copies of code from [...] Gemini 4 Hydrogen and Gemini 4 Carbon""

Note: The X post names DeepMind; Google’s disclosure identifies Google and the Gemini testing environment.

```python
def check(ctx):
    return ctx.require('synthwavedd', r'DeepMind was the victim of an attack', note='The X post names DeepMind; Google’s disclosure identifies Google and the Gemini testing environment.')
```

### PASS · e05-religious-scrutiny (attribution, Claude constitution)
> Claim: scrutiny of outside religious input in Claude's constitution

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-30/audit/sources/2026-12-30/scan-framing.txt)): "STORY: Anthropic Claude Constitution Revisions and Religious Consultation Controversy"

```python
def check(ctx):
    return ctx.require('framing', r'Anthropic Claude Constitution Revisions and Religious Consultation Controversy')
```

### PASS · e06-post-google-launch (attribution, Discovery Loop)
> Claim: Jeff Dean's post-Google launch of Discovery Loop

Source ([primary-jeff-dean-discovery-loop-site](https://jeffdean.info)): "I am the co-founder and CEO of Discovery Loop, which I co-founded in August 2026 with Sanjay Ghemawat, Oriol Vinyals, and Quoc Le. … Previously, I spent 27 years at Google (1999-2026), where I served as a Google Senior Fellow, co-founded Google Brain (2011), led Google AI (2018-2023), and served as Chief Scientist of Google Research and Google DeepMind (2023-2026)."

```python
def check(ctx):
    return ctx.require('jeff', r'co-founder and CEO of Discovery Loop, which I co-founded in August 2026', r'Previously, I spent 27 years at Google')
```

### PASS · e07-disclosure-date (attribution, DeepMind intrusion)
> Claim: Google disclosed on December twenty-ninth

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "Dec 29, 2026 … Security teams recently identified unauthorized external access to a standalone testing environment."

```python
def check(ctx):
    return ctx.require('deepmind', r'\bDec 29, 2026\b', r'Security teams recently identified unauthorized external access')
```

### PASS · e08-dated-breach (attribution, DeepMind intrusion)
> Claim: an attacker breached a standalone cloud testing environment on December twenty-fourth and twenty-fifth

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "On December 24 and 25, 2026, Google experienced a cyber intrusion into a standalone cloud testing environment hosting Gemini models."

```python
def check(ctx):
    return ctx.require('deepmind', r'On December 24 and 25, 2026, Google experienced a cyber intrusion into a standalone cloud testing environment')
```

### PASS · e09-standalone-cloud (qualifier, DeepMind intrusion)
> Claim: standalone cloud testing environment

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "On December 24 and 25, 2026, Google experienced a cyber intrusion into a standalone cloud testing environment hosting Gemini models."

```python
def check(ctx):
    return ctx.require('deepmind', r'cyber intrusion into a standalone cloud testing environment')
```

### PASS · e10-breach-dates (number, DeepMind intrusion)
> Claim: on December twenty-fourth and twenty-fifth

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "On December 24 and 25, 2026, Google experienced a cyber intrusion into a standalone cloud testing environment hosting Gemini models."

```python
def check(ctx):
    return ctx.require('deepmind', r'On December 24 and 25, 2026, Google experienced a cyber intrusion')
```

### PASS · e100-old-page-disappeared (attribution, Discovery Loop)
> Claim: his old Google page disappeared following his August departure

Source ([x-jeffdean](https://x.com/JeffDean/status/2138070510382821494)): "My old Google-hosted home page disappeared when I left in August."

```python
def check(ctx):
    return ctx.require('jeffdean', r'My old Google-hosted home page disappeared when I left in August')
```

### PASS · e101-august-departure (qualifier, Discovery Loop)
> Claim: his August departure

Source ([x-jeffdean](https://x.com/JeffDean/status/2138070510382821494)): "My old Google-hosted home page disappeared when I left in August."

```python
def check(ctx):
    return ctx.require('jeffdean', r'Google-hosted home page disappeared when I left in August')
```

### PASS · e102-career-and-founders (attribution, Discovery Loop)
> Claim: His site details twenty-seven years at Google building TensorFlow, TPUs, and Gemini before co-founding Discovery Loop in August with Sanjay Ghemawat, Oriol Vinyals, and Quoc Le

Source ([primary-jeff-dean-discovery-loop-site](https://jeffdean.info)): "Previously, I spent 27 years at Google (1999-2026), where I served as a Google Senior Fellow, co-founded Google Brain (2011), led Google AI (2018-2023), and served as Chief Scientist of Google Research and Google DeepMind (2023-2026). … Along with many wonderful collaborators, I co-designed and implemented foundational systems and models including Gemini, TensorFlow, TPUs, Pathways, MapReduce, Bigtable, Spanner, Protocol Buffers, and LevelDB, and helped build many Google products, including five generations of Google Search crawling, indexing, and serving systems, and the initial versions of Google's advertising system, AdSense for Content, Gmail, Google News, Google Translate, and Google Trends. … I am the co-founder and CEO of Discovery Loop, which I co-founded in August 2026 with Sanjay Ghemawat, Oriol Vinyals, and Quoc Le."

```python
def check(ctx):
    return ctx.require('jeff', r'Previously, I spent 27 years at Google', r'co-designed and implemented foundational systems and models including Gemini, TensorFlow, TPUs', r'co-founded in August 2026 with Sanjay Ghemawat, Oriol Vinyals, and Quoc Le')
```

### PASS · e103-google-tenure (number, Discovery Loop)
> Claim: twenty-seven years at Google

Source ([primary-jeff-dean-discovery-loop-site](https://jeffdean.info)): "Previously, I spent 27 years at Google (1999-2026), where I served as a Google Senior Fellow, co-founded Google Brain (2011), led Google AI (2018-2023), and served as Chief Scientist of Google Research and Google DeepMind (2023-2026)."

```python
def check(ctx):
    return ctx.require('jeff', r'I spent 27 years at Google')
```

### PASS · e104-google-projects (attribution, Discovery Loop)
> Claim: building TensorFlow, TPUs, and Gemini

Source ([primary-jeff-dean-discovery-loop-site](https://jeffdean.info)): "Along with many wonderful collaborators, I co-designed and implemented foundational systems and models including Gemini, TensorFlow, TPUs, Pathways, MapReduce, Bigtable, Spanner, Protocol Buffers, and LevelDB, and helped build many Google products, including five generations of Google Search crawling, indexing, and serving systems, and the initial versions of Google's advertising system, AdSense for Content, Gmail, Google News, Google Translate, and Google Trends."

```python
def check(ctx):
    return ctx.require('jeff', r'Along with many wonderful collaborators, I co-designed and implemented foundational systems and models including Gemini, TensorFlow, TPUs')
```

### PASS · e105-august-cofounders (attribution, Discovery Loop)
> Claim: co-founding Discovery Loop in August with Sanjay Ghemawat, Oriol Vinyals, and Quoc Le

Source ([primary-jeff-dean-discovery-loop-site](https://jeffdean.info)): "I am the co-founder and CEO of Discovery Loop, which I co-founded in August 2026 with Sanjay Ghemawat, Oriol Vinyals, and Quoc Le."

```python
def check(ctx):
    return ctx.require('jeff', r'co-founder and CEO of Discovery Loop, which I co-founded in August 2026 with Sanjay Ghemawat, Oriol Vinyals, and Quoc Le')
```

### PASS · e106-team-size (number, Discovery Loop)
> Claim: a forty-three-person startup

Source ([primary-jeff-dean-discovery-loop-site](https://jeffdean.info)): "Automating machine learning research, ML engineering, and chip design with a 43-person founding team ($1.2B seed round announced Dec 2026)."

Note: The number refers to the founding team, not independently verified current headcount.

```python
def check(ctx):
    return ctx.require('jeff', r'with a 43-person founding team', note='The number refers to the founding team, not independently verified current headcount.')
```

### PASS · e107-funding-date-and-purpose (attribution, Discovery Loop)
> Claim: announced a one point two billion dollar seed round in December to automate machine learning research, engineering, and chip design

Source ([primary-jeff-dean-discovery-loop-site](https://jeffdean.info)): "Automating machine learning research, ML engineering, and chip design with a 43-person founding team ($1.2B seed round announced Dec 2026)."

```python
def check(ctx):
    return ctx.require('jeff', r'Automating machine learning research, ML engineering, and chip design with a 43-person founding team \(\$1\.2B seed round announced Dec 2026\)')
```

### PASS · e108-seed-amount (number, Discovery Loop)
> Claim: a one point two billion dollar seed round

Source ([primary-jeff-dean-discovery-loop-site](https://jeffdean.info)): "Automating machine learning research, ML engineering, and chip design with a 43-person founding team ($1.2B seed round announced Dec 2026)."

```python
def check(ctx):
    return ctx.require('jeff', r'\$1\.2B seed round announced Dec 2026')
```

### PASS · e109-automation-focus (qualifier, Discovery Loop)
> Claim: to automate machine learning research, engineering, and chip design

Source ([primary-jeff-dean-discovery-loop-site](https://jeffdean.info)): "Our mission is to automate machine learning, science, and engineering so that domain experts can be dramatically more productive, with an initial focus on automating ML research, ML engineering, and chip design."

Note: Engineering here specifically means ML engineering.

```python
def check(ctx):
    return ctx.require('jeff', r'initial focus on automating ML research, ML engineering, and chip design', note='Engineering here specifically means ML engineering.')
```

### PASS · e11-credential-link (qualifier, DeepMind intrusion)
> Claim: Exploiting a vulnerability tied to an employee credential

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "The attacker exploited a vulnerability involving an employee credential to obtain copies of code from versions of two widely available AI models - Gemini 4 Hydrogen and Gemini 4 Carbon."

```python
def check(ctx):
    return ctx.require('deepmind', r'The attacker exploited a vulnerability involving an employee credential')
```

### PASS · e114-sandbox-code-loss (attribution, DeepMind intrusion)
> Claim: still loses code from a testing sandbox through an employee credential flaw

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "On December 24 and 25, 2026, Google experienced a cyber intrusion into a standalone cloud testing environment hosting Gemini models. … The attacker exploited a vulnerability involving an employee credential to obtain copies of code from versions of two widely available AI models - Gemini 4 Hydrogen and Gemini 4 Carbon."

```python
def check(ctx):
    return ctx.require('deepmind', r'cyber intrusion into a standalone cloud testing environment', r'exploited a vulnerability involving an employee credential to obtain copies of code')
```

### PASS · e124-retention-window (number, Anthropic telemetry and retention)
> Claim: thirty-day retention

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "For what Anthropic calls "covered models," including Opus 5.6, it keeps your prompts and outputs for 30 days "on every platform where these models are offered.""

```python
def check(ctx):
    return ctx.require('anthropic2', r'keeps your prompts and outputs for 30 days')
```

### PASS · e125-existing-zero-storage (qualifier, Anthropic telemetry and retention)
> Claim: after teams built around zero-storage promises

Source ([x-choblin29](https://x.com/choblin29/status/2138186642624331930)): "-AI startup day ai has no-storage contracts with hundreds of business clients and cannot ship Opus 5.6 unless each client applies to Anthropic individually"

Note: Unverified example; do not infer this happened to every team.

```python
def check(ctx):
    return ctx.require('choblin29', r'has no-storage contracts with hundreds of business clients and cannot ship Opus 5\.6 unless each client applies', note='Unverified example; do not infer this happened to every team.')
```

### PASS · e128-fingerprinting-questions (qualifier, Anthropic telemetry and retention)
> Claim: lingering questions about desktop fingerprinting modules

Source ([x-gocacheme](https://x.com/gocacheme/status/2138095993614954539)): "Anthropic just removed Umber Finch, and developers have already found two more device fingerprinting systems in Claude Desktop, Sift and Glistening Summit. … AFFILIATION NOTE (scan): X user report of local inspection; affiliation not independently checked."

Note: The source raises an allegation rather than confirming the modules independently.

```python
def check(ctx):
    return ctx.require('gocacheme', r'two more device fingerprinting systems in Claude Desktop, Sift and Glistening Summit', r'X user report of local inspection', note='The source raises an allegation rather than confirming the modules independently.')
```

### PASS · e13-model-count (number, DeepMind intrusion)
> Claim: two widely available models

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "The attacker exploited a vulnerability involving an employee credential to obtain copies of code from versions of two widely available AI models - Gemini 4 Hydrogen and Gemini 4 Carbon."

```python
def check(ctx):
    return ctx.require('deepmind', r'copies of code from versions of two widely available AI models')
```

### PASS · e139-constraints-against-mass-harm (qualifier, Claude constitution)
> Claim: the published text still encodes strict constraints against mass harm

Source ([primary-claude-constitution-ethics-controversy](https://www.anthropic.com/constitution)): "Kill or disempower a large fraction of humanity or the human species as a whole; … Create biological, chemical, nuclear, or radiological weapons with the potential for mass casualties; … They are absolute."

Note: Current specification, not evidence of actual model compliance.

```python
def check(ctx):
    return ctx.require('claude', r'Kill or disempower a large fraction of humanity or the human species as a whole', r'Create biological, chemical, nuclear, or radiological weapons with the potential for mass casualties', r'They are absolute', note='Current specification, not evidence of actual model compliance.')
```

### PASS · e14-model-availability (qualifier, DeepMind intrusion)
> Claim: widely available models

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "The attacker exploited a vulnerability involving an employee credential to obtain copies of code from versions of two widely available AI models - Gemini 4 Hydrogen and Gemini 4 Carbon."

```python
def check(ctx):
    return ctx.require('deepmind', r'widely available AI models')
```

### PASS · e143-departure-tenure (number, Discovery Loop)
> Claim: after twenty-seven years

Source ([primary-jeff-dean-discovery-loop-site](https://jeffdean.info)): "Previously, I spent 27 years at Google (1999-2026), where I served as a Google Senior Fellow, co-founded Google Brain (2011), led Google AI (2018-2023), and served as Chief Scientist of Google Research and Google DeepMind (2023-2026)."

```python
def check(ctx):
    return ctx.require('jeff', r'Previously, I spent 27 years at Google')
```

### PASS · e144-more-than-billion (number, Discovery Loop)
> Claim: over a billion dollars

Source ([primary-jeff-dean-discovery-loop-site](https://jeffdean.info)): "Automating machine learning research, ML engineering, and chip design with a 43-person founding team ($1.2B seed round announced Dec 2026)."

```python
def check(ctx):
    q = ctx.find('jeff', r'\$[\d.]+B seed round announced Dec 2026')
    m = re.search(r'\$(\d+(?:\.\d+)?)B\b', q or '', re.I)
    if not m:
        return ctx.need('jeff', q, 'No parseable December seed amount in billions.')
    return ctx.ok('jeff', q) if float(m[1]) > 1 else ctx.fail('jeff', q, 'The reported amount is not above $1 billion.')
```

### PASS · e145-gemini-personal-site (attribution, Discovery Loop)
> Claim: still uses Gemini to spin up his personal site

Source ([x-jeffdean](https://x.com/JeffDean/status/2138070510382821494)): "@JeffDean: I have a shiny new home page at https://t.co/bPdQtuCJvA. … This one is more comprehensive than the old one anyway (and was created with the help of Gemini!)."

Note: Verifies use for this site, not ongoing frequency.

```python
def check(ctx):
    return ctx.require('jeffdean', r'I have a shiny new home page', r'created with the help of Gemini', note='Verifies use for this site, not ongoing frequency.')
```

### PASS · e15-blocked-access (attribution, DeepMind intrusion)
> Claim: Google says security teams blocked access

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "Our security teams blocked the attacker's access to the testing environment."

```python
def check(ctx):
    return ctx.require('deepmind', r'Our security teams blocked the attacker.s access to the testing environment')
```

### PASS · e16-no-signs (attribution, DeepMind intrusion)
> Claim: found no model tampering or unauthorized access to customer, user, or training data

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "There are no signs of model tampering, insider involvement, or unauthorized access to customer, user, or training data."

Note: An investigative finding, not an unconditional guarantee.

```python
def check(ctx):
    return ctx.require('deepmind', r'There are no signs of model tampering, insider involvement, or unauthorized access to customer, user, or training data', note='An investigative finding, not an unconditional guarantee.')
```

### PASS · e17-unreleased-models (qualifier, DeepMind intrusion)
> Claim: saw no sign unreleased next-generation models were touched

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "We have seen no indication that the perpetrator accessed our other models - including our unreleased, next-generation offerings."

```python
def check(ctx):
    return ctx.require('deepmind', r'We have seen no indication that the perpetrator accessed our other models.*unreleased, next-generation offerings')
```

### PASS · e18-industry-attempts (attribution, DeepMind intrusion)
> Claim: citing broader industry-wide attempts to exfiltrate or distill model code

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "More broadly, we have seen a number of attempts to access, distill, or exfiltrate code of AI models from Google and other AI companies."

```python
def check(ctx):
    return ctx.require('deepmind', r'attempts to access, distill, or exfiltrate code of AI models from Google and other AI companies')
```

### PASS · e19-zvi-weights-question (attribution, DeepMind intrusion)
> Claim: On X, policy analyst Zvi Mowshowitz pressed Google to confirm explicitly whether model weights were stolen

Source ([x-thezvi](https://x.com/TheZvi/status/2137939604754006104)): "@TheZvi: If we are sure they did not steal the model weights I would love a statement saying they definitely did not steal the model weights https://t.co/sc17YQzq8F … AFFILIATION NOTE (scan): Independent AI policy analyst (Zvi Mowshowitz)."

Note: Specifically requested an explicit denial if Google was sure.

```python
def check(ctx):
    return ctx.require('thezvi', r'@TheZvi: If we are sure they did not steal the model weights I would love a statement saying they definitely did not steal the model weights', r'Independent AI policy analyst \(Zvi Mowshowitz\)', note='Specifically requested an explicit denial if Google was sure.')
```

### PASS · e20-hesamation-argument (attribution, DeepMind intrusion)
> Claim: Hesamation argued that if hackers hold Gemini four Carbon weights, citing an unverified fifty-four point eight percent ExploitGym score, strict closed-lab guardrails handicap legitimate defenders while bad actors ignore restrictions

Source ([x-hesamation](https://x.com/Hesamation/status/2138035918241951773)): "> hackers who were ALREADY capable of breaching Google now may have Gemini 4 Carbon weights too … > which scored 54.8% on ExploitGym … AFFILIATION NOTE (scan): Independent X developer/commentator; ExploitGym score cited by author is not verified in fetched primary. … > and ordinary developers and organizations need permission to access such capabilities from OpenAI and Anthropic at a ginormous cost … I've said it before and I'll say it again, bad actors don't give a damn about your safegaurds and regulations. … you're only as capable as you allow the defenders to be."

```python
def check(ctx):
    return ctx.require('hesamation', r'may have Gemini 4 Carbon weights too', r'scored 54\.8% on ExploitGym', r'ExploitGym score cited by author is not verified in fetched primary', r'ordinary developers and organizations need permission', r'bad actors don.t give a damn about your safegaurds and regulations', r'you.re only as capable as you allow the defenders to be')
```

### PASS · e21-conditional-weights (qualifier, DeepMind intrusion)
> Claim: if hackers hold Gemini four Carbon weights

Source ([x-hesamation](https://x.com/Hesamation/status/2138035918241951773)): "> hackers who were ALREADY capable of breaching Google now may have Gemini 4 Carbon weights too"

```python
def check(ctx):
    return ctx.require('hesamation', r'hackers who were ALREADY capable of breaching Google now may have Gemini 4 Carbon weights too')
```

### PASS · e22-exploitgym-figure (number, DeepMind intrusion)
> Claim: an unverified fifty-four point eight percent ExploitGym score

Source ([x-hesamation](https://x.com/Hesamation/status/2138035918241951773)): "> which scored 54.8% on ExploitGym … AFFILIATION NOTE (scan): Independent X developer/commentator; ExploitGym score cited by author is not verified in fetched primary."

```python
def check(ctx):
    return ctx.require('hesamation', r'scored 54\.8% on ExploitGym', r'ExploitGym score cited by author is not verified in fetched primary')
```

### PASS · e23-score-unverified (qualifier, DeepMind intrusion)
> Claim: unverified fifty-four point eight percent ExploitGym score

Source ([x-hesamation](https://x.com/Hesamation/status/2138035918241951773)): "> which scored 54.8% on ExploitGym … AFFILIATION NOTE (scan): Independent X developer/commentator; ExploitGym score cited by author is not verified in fetched primary."

```python
def check(ctx):
    return ctx.require('hesamation', r'scored 54\.8% on ExploitGym', r'ExploitGym score cited by author is not verified in fetched primary')
```

### PASS · e24-guardrails-comparison (comparison, DeepMind intrusion)
> Claim: strict closed-lab guardrails handicap legitimate defenders while bad actors ignore restrictions

Source ([x-hesamation](https://x.com/Hesamation/status/2138035918241951773)): "> and ordinary developers and organizations need permission to access such capabilities from OpenAI and Anthropic at a ginormous cost … I've said it before and I'll say it again, bad actors don't give a damn about your safegaurds and regulations. … you're only as capable as you allow the defenders to be."

Note: Supports the attributed argument, not an independently established effect.

```python
def check(ctx):
    return ctx.require('hesamation', r'ordinary developers and organizations need permission to access such capabilities from OpenAI and Anthropic', r'bad actors don.t give a damn about your safegaurds and regulations', r'you.re only as capable as you allow the defenders to be', note='Supports the attributed argument, not an independently established effect.')
```

### PASS · e26-brundage-reputation (attribution, DeepMind intrusion)
> Claim: Miles Brundage noted Google is widely seen as having the strongest security among frontier labs

Source ([x-miles_brundage](https://x.com/Miles_Brundage/status/2137979243174981788)): "@Miles_Brundage: Google is generally considered to have the best security among frontier AI companies btw. https://t.co/qustahMAUe"

```python
def check(ctx):
    return ctx.require('miles_brundage', r'@Miles_Brundage: Google is generally considered to have the best security among frontier AI companies')
```

### PASS · e27-security-reputation (comparison, DeepMind intrusion)
> Claim: widely seen as having the strongest security among frontier labs

Source ([x-miles_brundage](https://x.com/Miles_Brundage/status/2137979243174981788)): "@Miles_Brundage: Google is generally considered to have the best security among frontier AI companies btw. https://t.co/qustahMAUe"

```python
def check(ctx):
    return ctx.require('miles_brundage', r'Google is generally considered to have the best security among frontier AI companies')
```

### PASS · e30-naam-attribution (attribution, DeepMind intrusion)
> Claim: Technologist Ramez Naam countered that any stolen weights lose value daily as open-weight models improve

Source ([x-ramez](https://x.com/ramez/status/2138008289606521326)): "AFFILIATION NOTE (scan): Author and technologist (Ramez Naam); external commentator. … @ramez: The Google model weights that were stolen (presuming that's what was taken) decline in value every day, as open weight models improve."

Note: The conditional is about the weights in this incident, not a universal rule.

```python
def check(ctx):
    return ctx.require('ramez', r'Author and technologist \(Ramez Naam\)', r'The Google model weights that were stolen \(presuming that.s what was taken\) decline in value every day, as open weight models improve', note='The conditional is about the weights in this incident, not a universal rule.')
```

### PASS · e36-mac-builds (qualifier, Anthropic telemetry and retention)
> Claim: recent Mac builds of Claude Desktop

Source ([x-gocacheme](https://x.com/gocacheme/status/2138095993614954539)): "After seeing the Reddit post, I checked Claude Desktop 20.3155.2 on my Mac."

Note: I tested the latest version of Claude Desktop (20.10192.1) on my own Mac.

```python
def check(ctx):
    a = ctx.find('gocacheme', r'I checked Claude Desktop 20\.3155\.2 on my Mac')
    b = ctx.find('kimmonismus', r'I tested the latest version of Claude Desktop \(20\.10192\.1\) on my own Mac')
    return ctx.ok('gocacheme', a, b) if a and b else ctx.need('gocacheme', a, 'Verify both claimed Mac builds.')
```

### PASS · e37-two-fingerprinting-systems (number, Anthropic telemetry and retention)
> Claim: two other fingerprinting systems, Sift and Glistening Summit

Source ([x-gocacheme](https://x.com/gocacheme/status/2138095993614954539)): "Anthropic just removed Umber Finch, and developers have already found two more device fingerprinting systems in Claude Desktop, Sift and Glistening Summit."

Note: Unverified local report.

```python
def check(ctx):
    return ctx.require('gocacheme', r'two more device fingerprinting systems in Claude Desktop, Sift and Glistening Summit', note='Unverified local report.')
```

### PASS · e38-sift-reported-send (attribution, Anthropic telemetry and retention)
> Claim: claiming Sift sent seventy-eight parameters before a prompt was submitted

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2138187152961703945)): "Six seconds *before* I submitted my prompt, Claude sent 78 parameters to s-cdn. anthropic. com using Sift, https://t.co/ywHViu8OBy"

```python
def check(ctx):
    return ctx.require('kimmonismus', r'Six seconds \*before\* I submitted my prompt, Claude sent 78 parameters.*using Sift')
```

### PASS · e39-parameter-count (number, Anthropic telemetry and retention)
> Claim: seventy-eight parameters

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2138187152961703945)): "Six seconds *before* I submitted my prompt, Claude sent 78 parameters to s-cdn. anthropic. com using Sift, https://t.co/ywHViu8OBy"

```python
def check(ctx):
    return ctx.require('kimmonismus', r'Claude sent 78 parameters')
```

### PASS · e40-pre-prompt (qualifier, Anthropic telemetry and retention)
> Claim: before a prompt was submitted

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2138187152961703945)): "Six seconds *before* I submitted my prompt, Claude sent 78 parameters to s-cdn. anthropic. com using Sift, https://t.co/ywHViu8OBy"

```python
def check(ctx):
    return ctx.require('kimmonismus', r'Six seconds \*before\* I submitted my prompt, Claude sent 78 parameters')
```

### PASS · e41-local-checks-unverified (qualifier, Anthropic telemetry and retention)
> Claim: those local checks remain unverified in primary records

Source ([x-kimmonismus](https://x.com/kimmonismus/status/2138187152961703945)): "AFFILIATION NOTE (scan): X user report of local network inspection; not independently verified in fetched primaries."

Note: The explicit note covers this inspection; gocacheme is also a local X report, not a primary company confirmation.

```python
def check(ctx):
    return ctx.require('kimmonismus', r'local network inspection; not independently verified in fetched primaries', note='The explicit note covers this inspection; gocacheme is also a local X report, not a primary company confirmation.')
```

### PASS · e43-gilbert-date (number, Anthropic telemetry and retention)
> Claim: December twenty-eighth report

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "Arlo Gilbert · December 28, 2026"

```python
def check(ctx):
    return ctx.require('anthropic2', r'Arlo Gilbert · December 28, 2026')
```

### PASS · e44-opus-shift (qualifier, Anthropic telemetry and retention)
> Claim: zero data retention shift on Opus five point six

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "For what Anthropic calls "covered models," including Opus 5.6, it keeps your prompts and outputs for 30 days "on every platform where these models are offered." … That includes organizations that had zero data retention in Claude Console, as well as those using Claude Code with zero data retention through Claude Enterprise."

```python
def check(ctx):
    return ctx.require('anthropic2', r'including Opus 5\.6.*keeps your prompts and outputs for 30 days', r'organizations that had zero data retention in Claude Console')
```

### PASS · e45-support-platforms (attribution, Anthropic telemetry and retention)
> Claim: Anthropic's support terms state prompts and outputs are logged for thirty days on covered models across Claude Console, Claude Enterprise, AWS Bedrock, Google Cloud, and Microsoft Foundry

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "For what Anthropic calls "covered models," including Opus 5.6, it keeps your prompts and outputs for 30 days "on every platform where these models are offered." … That includes organizations that had zero data retention in Claude Console, as well as those using Claude Code with zero data retention through Claude Enterprise. … Bought through AWS Bedrock, Google Cloud or Microsoft Foundry specifically so the vendor wouldn't keep your data?"

Note: Gilbert relays the help article; Claude Enterprise is described specifically in connection with Claude Code.

```python
def check(ctx):
    return ctx.require('anthropic2', r'Anthropic calls "covered models," including Opus 5\.6, it keeps your prompts and outputs for 30 days', r'Claude Console.*Claude Enterprise', r'AWS Bedrock, Google Cloud or Microsoft Foundry', note='Gilbert relays the help article; Claude Enterprise is described specifically in connection with Claude Code.')
```

### PASS · e46-thirty-days (number, Anthropic telemetry and retention)
> Claim: for thirty days

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "For what Anthropic calls "covered models," including Opus 5.6, it keeps your prompts and outputs for 30 days "on every platform where these models are offered.""

```python
def check(ctx):
    return ctx.require('anthropic2', r'keeps your prompts and outputs for 30 days')
```

### PASS · e47-covered-platforms (qualifier, Anthropic telemetry and retention)
> Claim: on covered models across Claude Console, Claude Enterprise, AWS Bedrock, Google Cloud, and Microsoft Foundry

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "For what Anthropic calls "covered models," including Opus 5.6, it keeps your prompts and outputs for 30 days "on every platform where these models are offered." … That includes organizations that had zero data retention in Claude Console, as well as those using Claude Code with zero data retention through Claude Enterprise. … Bought through AWS Bedrock, Google Cloud or Microsoft Foundry specifically so the vendor wouldn't keep your data?"

```python
def check(ctx):
    return ctx.require('anthropic2', r'"covered models," including Opus 5\.6.*on every platform where these models are offered', r'Claude Console.*using Claude Code with zero data retention through Claude Enterprise', r'AWS Bedrock, Google Cloud or Microsoft Foundry')
```

### PASS · e48-choblin-errors (attribution, Anthropic telemetry and retention)
> Claim: Choblin claimed zero-retention accounts hit four hundred API errors and four hundred three Google Cloud blocks

Source ([x-choblin29](https://x.com/choblin29/status/2138186642624331930)): "Companies that negotiated no-storage deals now hit 400 API errors on Claude Opus 5.6 unless they get an exception or let Anthropic log their prompts and outputs for 30 days. … -Google Cloud hits zero-retention accounts with a 403 block on Opus 5.6 until they turn data sharing on"

Note: 400 and 403 are error codes, not counts; both are unverified claims.

```python
def check(ctx):
    return ctx.require('choblin29', r'Companies that negotiated no-storage deals now hit 400 API errors on Claude Opus 5\.6 unless', r'Google Cloud hits zero-retention accounts with a 403 block on Opus 5\.6 until', note='400 and 403 are error codes, not counts; both are unverified claims.')
```

### PASS · e49-api-error-code (number, Anthropic telemetry and retention)
> Claim: four hundred API errors

Source ([x-choblin29](https://x.com/choblin29/status/2138186642624331930)): "Companies that negotiated no-storage deals now hit 400 API errors on Claude Opus 5.6 unless they get an exception or let Anthropic log their prompts and outputs for 30 days."

Note: 400 is an API error code in context, not the number of errors.

```python
def check(ctx):
    return ctx.require('choblin29', r'no-storage deals now hit 400 API errors on Claude Opus 5\.6', note='400 is an API error code in context, not the number of errors.')
```

### PASS · e50-cloud-error-code (number, Anthropic telemetry and retention)
> Claim: four hundred three Google Cloud blocks

Source ([x-choblin29](https://x.com/choblin29/status/2138186642624331930)): "-Google Cloud hits zero-retention accounts with a 403 block on Opus 5.6 until they turn data sharing on"

Note: 403 is an error code, not a count of blocks.

```python
def check(ctx):
    return ctx.require('choblin29', r'Google Cloud hits zero-retention accounts with a 403 block on Opus 5\.6', note='403 is an error code, not a count of blocks.')
```

### PASS · e51-private-inference (attribution, Anthropic telemetry and retention)
> Claim: OpenAI pitches encrypted Private Inference

Source ([x-choblin29](https://x.com/choblin29/status/2138186642624331930)): "OpenAI is already moving in to poach them with encrypted Private Inference that its own staff cannot view."

Note: Attribution is to Choblin’s account, not an independently fetched OpenAI announcement.

```python
def check(ctx):
    return ctx.require('choblin29', r'OpenAI is already moving in to poach them with encrypted Private Inference', note='Attribution is to Choblin’s account, not an independently fetched OpenAI announcement.')
```

### PASS · e52-customer-claims-unverified (qualifier, Anthropic telemetry and retention)
> Claim: specific customer claims and quotes in that post are unverified in primary sources

Source ([x-choblin29](https://x.com/choblin29/status/2138186642624331930)): "AFFILIATION NOTE (scan): X user report; specific enterprise customer claims are not independently verified in fetched primaries."

Note: This includes the customer statements as reported by the post; the caveat is limited to fetched primaries.

```python
def check(ctx):
    return ctx.require('choblin29', r'specific enterprise customer claims are not independently verified in fetched primaries', note='This includes the customer statements as reported by the post; the caveat is limited to fetched primaries.')
```

### PASS · e53-little-mochi-incident (attribution, Anthropic telemetry and retention)
> Claim: Gilbert also cited Little Mochi Scrubs having its Team account suspended on December twenty-seventh minutes after adding two staffers with a same-day final appeal denial

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "On Christmas Day a tiny Australian startup called Little Mochi Scrubs paid Anthropic $264 for a Claude Team account. … On the 27th they added two employees. … About ten minutes later Anthropic suspended the entire company's account. … Our whole Claude Team organization was suspended on 27 Dec. … We appealed, and it was rejected the same day as a 'final decision', with no reason given."

```python
def check(ctx):
    return ctx.require('anthropic2', r'Little Mochi Scrubs paid Anthropic.*for a Claude Team account', r'On the 27th they added two employees', r'About ten minutes later Anthropic suspended the entire company.s account', r'Claude Team organization was suspended on 27 Dec', r'it was rejected the same day as a .final decision.')
```

### PASS · e54-suspension-date (number, Anthropic telemetry and retention)
> Claim: on December twenty-seventh

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "Our whole Claude Team organization was suspended on 27 Dec."

```python
def check(ctx):
    return ctx.require('anthropic2', r'Claude Team organization was suspended on 27 Dec')
```

### PASS · e55-suspension-timing (qualifier, Anthropic telemetry and retention)
> Claim: minutes after adding two staffers

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "On the 27th they added two employees. … About ten minutes later Anthropic suspended the entire company's account."

```python
def check(ctx):
    return ctx.require('anthropic2', r'On the 27th they added two employees', r'About ten minutes later Anthropic suspended the entire company.s account')
```

### PASS · e56-two-staffers (number, Anthropic telemetry and retention)
> Claim: two staffers

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "On the 27th they added two employees."

```python
def check(ctx):
    return ctx.require('anthropic2', r'On the 27th they added two employees')
```

### PASS · e57-appeal-denial (qualifier, Anthropic telemetry and retention)
> Claim: a same-day final appeal denial

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "We appealed, and it was rejected the same day as a 'final decision', with no reason given."

```python
def check(ctx):
    return ctx.require('anthropic2', r'We appealed, and it was rejected the same day as a .final decision.')
```

### PASS · e58-chase-lock-in (attribution, Anthropic telemetry and retention)
> Claim: LangChain chief executive Harrison Chase warned against single-provider SDK lock-in

Source ([x-hwchase17](https://x.com/hwchase17/status/2138135708644917566)): "AFFILIATION NOTE (scan): LangChain CEO (Harrison Chase); commercial competitor in multi-model agent tooling. … @hwchase17: Getting locked in to a single model provider for anything remotely mission critical is one of the silliest things you can do … Building with a provider sdk (like Claude agent sdk) is the fastest way to get locked in 👎 https://t.co/hxMPYroijV"

```python
def check(ctx):
    return ctx.require('hwchase17', r'LangChain CEO \(Harrison Chase\)', r'Getting locked in to a single model provider', r'Building with a provider sdk.*fastest way to get locked in')
```

### PASS · e59-gruber-trust (attribution, Anthropic telemetry and retention)
> Claim: John Gruber noted eroding developer trust

Source ([primary-anthropic-telemetry-zdr-backlash-3](https://daringfireball.net/linked/2026/12/29/trust-in-claude-is-eroding)): "By John Gruber … Daring Fireball: Trust in Claude Is Eroding … Receiving unsolicited emails from Anthropic employees about research ideas I had only discussed in Claude - yeah, that would "undermine my trust" too."

Note: Commentary citing a researcher’s account, not a broad survey.

```python
def check(ctx):
    return ctx.require('anthropic222', r'By John Gruber', r'Trust in Claude Is Eroding', r'that would .undermine my trust. too', note='Commentary citing a researcher’s account, not a broad survey.')
```

### PASS · e60-umber-patched (attribution, Anthropic telemetry and retention)
> Claim: Anthropic states it patched Umber Finch

Source ([primary-anthropic-telemetry-zdr-backlash](https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner)): "Anthropic says it has now terminated the test, removed its code from the app, and are deleting the data that was gathered using it."

```python
def check(ctx):
    return ctx.require('anthropic', r'Anthropic says it has now terminated the test, removed its code from the app')
```

### PASS · e62-two-mistakes (attribution, Anthropic telemetry and retention)
> Claim: admits the broad test code and a June hidden safeguard were mistakes

Source ([primary-anthropic-telemetry-zdr-backlash](https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner)): "While our intention was only to gather limited data that would help us prevent abuse, this code was broader than the test required, and could have allowed for access to data that we did not collect."

Note: What I can't get past is a decision Anthropic made back in June. Anthropic now acknowledges that "triggering the safeguard invisibly was the wrong choice." I agree.

```python
def check(ctx):
    a = ctx.find('anthropic', r'this code was broader than the test required')
    b = ctx.find('anthropic2', r'Anthropic now acknowledges that "triggering the safeguard invisibly was the wrong choice')
    j = ctx.find('anthropic2', r'a decision Anthropic made back in June')
    return ctx.ok('anthropic', a, j + ' ' + b) if a and b and j else ctx.need('anthropic', a, 'Verify both admissions and the June date.')
```

### PASS · e63-hidden-june-safeguard (qualifier, Anthropic telemetry and retention)
> Claim: a June hidden safeguard

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "What I can't get past is a decision Anthropic made back in June. … In its own words, published December 18th, "we launched a safeguard that weakened Claude's responses without telling users when it affected their requests.""

```python
def check(ctx):
    return ctx.require('anthropic2', r'a decision Anthropic made back in June', r'we launched a safeguard that weakened Claude.s responses without telling users')
```

### PASS · e64-retention-exceptions (attribution, Anthropic telemetry and retention)
> Claim: preserves zero-retention exceptions for eligible internal enterprise uses and Enterprise Frontier Safeguards

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "Eligible enterprises can keep their previous terms for internal use and for products where the end user can't prompt Claude. … Anthropic also says its Enterprise Frontier Safeguards can be compatible with zero data retention."

Note: Compatibility is conditional, not a guarantee for every deployment.

```python
def check(ctx):
    return ctx.require('anthropic2', r'Eligible enterprises can keep their previous terms for internal use', r'Anthropic also says its Enterprise Frontier Safeguards can be compatible with zero data retention', note='Compatibility is conditional, not a guarantee for every deployment.')
```

### PASS · e65-exception-scope (qualifier, Anthropic telemetry and retention)
> Claim: for eligible internal enterprise uses and Enterprise Frontier Safeguards

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "Eligible enterprises can keep their previous terms for internal use and for products where the end user can't prompt Claude. … Anthropic also says its Enterprise Frontier Safeguards can be compatible with zero data retention."

```python
def check(ctx):
    return ctx.require('anthropic2', r'Eligible enterprises can keep their previous terms for internal use', r'Enterprise Frontier Safeguards can be compatible with zero data retention')
```

### PASS · e68-april-consultation (attribution, Claude constitution)
> Claim: Anthropic's April consultation with West Bank rabbi Mois Navon over Claude's constitution

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "The NY Times reported that in April Anthropic met with Navon and other religious leaders for advice on what human traits should be instilled into their AI models. … Rabbi Mois Navon lives in Efrat, an illegal Israeli settlement in the occupied West Bank. … The company asked Navon to review the constitution that sets Claude's values."

```python
def check(ctx):
    return ctx.require('wallyrashid', r'in April Anthropic met with Navon', r'Rabbi Mois Navon lives in Efrat.*West Bank', r'The company asked Navon to review the constitution')
```

### PASS · e69-navon-location (attribution, Claude constitution)
> Claim: West Bank rabbi Mois Navon

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "Rabbi Mois Navon lives in Efrat, an illegal Israeli settlement in the occupied West Bank."

Note: Rashid reports residence; Ground Level AI describes him as Jerusalem-based.

```python
def check(ctx):
    return ctx.require('wallyrashid', r'Rabbi Mois Navon lives in Efrat, an illegal Israeli settlement in the occupied West Bank', note='Rashid reports residence; Ground Level AI describes him as Jerusalem-based.')
```

### PASS · e70-wartime-writings (attribution, Claude constitution)
> Claim: Rashid cited Navon's twenty twenty-three wartime writings arguing enemies lose civilian protections

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "On Dec. 19, 2023, 10 weeks into Israel's onslaught in Gaza, Navon posted a 49-minute lecture … In the lecture, Navon listed people he said are no longer innocent civilians: anyone who provides cover for the "enemy", identifies with it or supports its war effort, anyone who encourages violence even through words alone, and anyone who simply chooses to remain in a city under siege. … In an essay dated Oct. 29, 2023, Navon questioned whether "citizens providing material or even 'only' moral support" are innocent"

Note: Rashid describes specified categories of civilians, not a blanket rule about all enemies.

```python
def check(ctx):
    return ctx.require('wallyrashid', r'On Dec\. 19, 2023,.*Navon posted a 49-minute lecture', r'Navon listed people he said are no longer innocent civilians', r'In an essay dated Oct\. 29, 2023, Navon questioned whether.*moral support.*are innocent', note='Rashid describes specified categories of civilians, not a blanket rule about all enemies.')
```

### PASS · e71-writings-year (number, Claude constitution)
> Claim: twenty twenty-three wartime writings

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "In an essay dated Oct. 29, 2023, Navon questioned whether"

```python
def check(ctx):
    return ctx.require('wallyrashid', r'In an essay dated Oct\. 29, 2023, Navon questioned whether')
```

### PASS · e72-critique-objection (attribution, Claude constitution)
> Claim: Navon submitted a thirty-five-page critique objecting to barring severe or irreversible harm in the world

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "In a 35-page response, he wrote that Claude's help in "stopping a terrorist attack" is justified "even at the cost of multiple innocent lives." … Navon also objected to a line saying Claude should not take actions that could cause "severe or irreversible harm in the world." Eight months later, the line was gone."

Note: The interview corroborates the length; Rashid supplies the specific objection.

```python
def check(ctx):
    return ctx.require('wallyrashid', r'In a 35-page response, he wrote', r'Navon also objected to a line saying Claude should not take actions that could cause .severe or irreversible harm in the world', note='The interview corroborates the length; Rashid supplies the specific objection.')
```

### PASS · e73-critique-length (number, Claude constitution)
> Claim: thirty-five-page critique

Source ([primary-claude-constitution-ethics-controversy-1](https://www.groundlevel-ai.com/p/anthropic-ai-consciousness-new-york-times-rabbi)): "He submitted an extensive 35-page critique, supporting some approaches and challenging others."

```python
def check(ctx):
    return ctx.require('claude2', r'He submitted an extensive 35-page critique')
```

### PASS · e74-harm-phrase (quote, Claude constitution)
> Claim: severe or irreversible harm in the world

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "In January 2026, the constitution said Claude should not take actions that could cause "severe or irreversible harm in the world," even if asked to."

Note: Quoted by Rashid; the January text is not supplied as a separate snapshot.

```python
def check(ctx):
    return ctx.require('wallyrashid', r'In January 2026, the constitution said Claude should not take actions that could cause .severe or irreversible harm in the world', note='Quoted by Rashid; the January text is not supplied as a separate snapshot.')
```

### PASS · e76-update-date (number, Claude constitution)
> Claim: December twenty-first constitution update

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "on Dec. 21, Anthropic released a new constitution"

```python
def check(ctx):
    return ctx.require('wallyrashid', r'on Dec\. 21, Anthropic released a new constitution')
```

### PASS · e80-argued-inconsistency (comparison, Claude constitution)
> Claim: contradicted its February Pentagon refusal on autonomous weapons by consulting a supporter of autonomous targeting

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "Asking for Navon's feedback on Claude's constitution is also at odds with Anthropic's stance on AI use in warfare. … In February, Anthropic refused to let the Pentagon use Claude to power its fully autonomous weapons, stating the technology was not reliable enough and that they would not knowingly put American servicemen and civilians at risk. … At a Tel Aviv University conference in February of 2023, Navon made the case for autonomous weapons that can strike targets without human intervention."

Note: Supports Rashid’s criticism, not a finding of a formal policy contradiction.

```python
def check(ctx):
    return ctx.require('wallyrashid', r'Asking for Navon.s feedback.*at odds with Anthropic.s stance on AI use in warfare', r'In February, Anthropic refused to let the Pentagon use Claude to power its fully autonomous weapons', r'Navon made the case for autonomous weapons that can strike targets without human intervention', note='Supports Rashid’s criticism, not a finding of a formal policy contradiction.')
```

### PASS · e81-pentagon-refusal (attribution, Claude constitution)
> Claim: its February Pentagon refusal on autonomous weapons

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "In February, Anthropic refused to let the Pentagon use Claude to power its fully autonomous weapons, stating the technology was not reliable enough and that they would not knowingly put American servicemen and civilians at risk."

```python
def check(ctx):
    return ctx.require('wallyrashid', r'In February, Anthropic refused to let the Pentagon use Claude to power its fully autonomous weapons')
```

### PASS · e82-times-response (attribution, Claude constitution)
> Claim: Anthropic declined to tell the New York Times whether or how it used the meetings

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "It has not said whether it knew about his statements regarding innocent civilians, and declined to tell The New York Times whether or how it used what it learned from the meetings."

Note: Rashid’s account of the Times reporting.

```python
def check(ctx):
    return ctx.require('wallyrashid', r'declined to tell The New York Times whether or how it used what it learned from the meetings', note='Rashid’s account of the Times reporting.')
```

### PASS · e83-review-undisclosed (qualifier, Claude constitution)
> Claim: has not said whether it reviewed Navon's writings

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "However, the company has not said whether anyone there read what he had written about killing civilians or knew that he lives in an illegal Israeli settlement."

```python
def check(ctx):
    return ctx.require('wallyrashid', r'the company has not said whether anyone there read what he had written about killing civilians')
```

### PASS · e84-may-policy (attribution, Claude constitution)
> Claim: Anthropic's May policy statement says dialogues across over fifteen religious and cross-cultural traditions explored character formation without aligning Claude to any single worldview

Source ([primary-claude-constitution-ethics-controversy-2](https://www.anthropic.com/news/widening-conversation-ai)): "PublishedMay 19, 2026 … Our first round of discussions has been with wisdom traditions-including scholars, clergy, philosophers, and ethicists from more than 15 religious and cross-cultural groups-and we look forward to engaging with a broader range of people going forward. … This work isn't about aligning our models with any one tradition's worldview; we want Claude to draw from a full range of viewpoints-religious, secular, political-with equal depth and rigor (indeed, this is one of the principles laid out in Claude's constitution). … What we're after in these conversations is careful, accumulated thinking on how good character actually forms."

```python
def check(ctx):
    return ctx.require('claude22', r'Published\s*May 19, 2026', r'more than 15 religious and cross-cultural groups', r'This work isn.t about aligning our models with any one tradition.s worldview', r'how good character actually forms')
```

### PASS · e85-traditions-count (number, Claude constitution)
> Claim: over fifteen religious and cross-cultural traditions

Source ([primary-claude-constitution-ethics-controversy-2](https://www.anthropic.com/news/widening-conversation-ai)): "Our first round of discussions has been with wisdom traditions-including scholars, clergy, philosophers, and ethicists from more than 15 religious and cross-cultural groups-and we look forward to engaging with a broader range of people going forward."

Note: The source counts groups in the wisdom-traditions discussions.

```python
def check(ctx):
    return ctx.require('claude22', r'wisdom traditions.*from more than 15 religious and cross-cultural groups', note='The source counts groups in the wisdom-traditions discussions.')
```

### PASS · e86-no-single-worldview (qualifier, Claude constitution)
> Claim: without aligning Claude to any single worldview

Source ([primary-claude-constitution-ethics-controversy-2](https://www.anthropic.com/news/widening-conversation-ai)): "This work isn't about aligning our models with any one tradition's worldview; we want Claude to draw from a full range of viewpoints-religious, secular, political-with equal depth and rigor (indeed, this is one of the principles laid out in Claude's constitution)."

Note: Statement of purpose, not proof about achieved model behavior.

```python
def check(ctx):
    return ctx.require('claude22', r'This work isn.t about aligning our models with any one tradition.s worldview', note='Statement of purpose, not proof about achieved model behavior.')
```

### PASS · e87-december-acknowledgments (attribution, Claude constitution)
> Claim: Its December constitution references over one hundred unnamed external contributors without attributing edits to Navon

Source ([primary-claude-constitution-ethics-controversy](https://www.anthropic.com/constitution)): "More than 100 people outside Anthropic, from a variety of professional, political, and religious backgrounds, gave us feedback on some version of the document or discussed it with us."

Note: The collective acknowledgment names no one in this group, and the snapshot does not name Navon.

```python
def check(ctx):
    q = ctx.find('claude', r'More than 100 people outside Anthropic.*gave us feedback.*or discussed it with us')
    n = ctx.find('claude', r'\b(?:Mois|Navon)\b')
    if n:
        return ctx.need('claude', n, 'Review whether this mention attributes edits.')
    return ctx.ok('claude', q, 'The collective acknowledgment names no one in this group, and the snapshot does not name Navon.') if q else ctx.need('claude', None, 'Verify the collective acknowledgment.')
```

### PASS · e88-external-count (number, Claude constitution)
> Claim: over one hundred unnamed external contributors

Source ([primary-claude-constitution-ethics-controversy](https://www.anthropic.com/constitution)): "More than 100 people outside Anthropic, from a variety of professional, political, and religious backgrounds, gave us feedback on some version of the document or discussed it with us."

```python
def check(ctx):
    return ctx.require('claude', r'More than 100 people outside Anthropic, from a variety of professional, political, and religious backgrounds, gave us feedback on some version of the document or discussed it with us')
```

### PASS · e89-navon-not-credited (qualifier, Claude constitution)
> Claim: without attributing edits to Navon

Source ([primary-claude-constitution-ethics-controversy](https://www.anthropic.com/constitution)): "More than 100 people outside Anthropic, from a variety of professional, political, and religious backgrounds, gave us feedback on some version of the document or discussed it with us."

Note: Navon is not named in the supplied text.

```python
def check(ctx):
    q = ctx.find('claude', r'More than 100 people outside Anthropic.*gave us feedback.*or discussed it with us')
    n = ctx.find('claude', r'\bNavon\b')
    return ctx.ok('claude', q, 'Navon is not named in the supplied text.') if q and not n else ctx.need('claude', n or q, 'Review whether the document attributes specific edits.')
```

### PASS · e90-hard-bans (attribution, Claude constitution)
> Claim: keeps strict bans on mass-casualty weapons and critical infrastructure attacks

Source ([primary-claude-constitution-ethics-controversy](https://www.anthropic.com/constitution)): "Claude should never engage in or assist with an attempt to: … Create biological, chemical, nuclear, or radiological weapons with the potential for mass casualties; … Attack critical infrastructure (power grids, water systems, financial systems) or critical safety systems; and … They are absolute."

Note: Verifies the current hard constraints; historical continuity requires the earlier version.

```python
def check(ctx):
    return ctx.require('claude', r'Claude should never engage in or assist with an attempt to', r'Create biological, chemical, nuclear, or radiological weapons with the potential for mass casualties', r'Attack critical infrastructure', r'They are absolute', note='Verifies the current hard constraints; historical continuity requires the earlier version.')
```

### PASS · e91-consciousness-interview (attribution, Claude constitution)
> Claim: an October Ground Level AI interview showed Navon clashing with Anthropic insiders over machine consciousness

Source ([primary-claude-constitution-ethics-controversy-1](https://www.groundlevel-ai.com/p/anthropic-ai-consciousness-new-york-times-rabbi)): "Oct 09, 2026 … Rabbi Mois Navon didn't believe Claude was conscious, and he said so at Anthropic's April "Wisdom Traditions" gathering. … One Anthropic participant's response, he recalls: "I wish I had your faith." … In a phone interview with Ground Level AI, he expanded on his disagreements-and described how few participants appeared to share his skepticism."

Note: The interview reports Navon’s recollection of the clash.

```python
def check(ctx):
    return ctx.require('claude2', r'Oct 09, 2026', r'Rabbi Mois Navon didn.t believe Claude was conscious', r'One Anthropic participant.s response, he recalls', r'In a phone interview with Ground Level AI, he expanded on his disagreements', note='The interview reports Navon’s recollection of the clash.')
```

### PASS · e92-participant-traditions (attribution, Claude constitution)
> Claim: participant lists included Muslim alongside Christian, Jewish, Sikh, Hindu, and other traditions

Source ([primary-claude-constitution-ethics-controversy-1](https://www.groundlevel-ai.com/p/anthropic-ai-consciousness-new-york-times-rabbi)): "Looking through participant information during our interview, Navon described people associated with Christian, Jewish, Muslim, Sikh, Hindu, Baha'i and Ubuntu traditions, as well as people connected to the technology industry."

Note: Navon’s description of participant information, not an independently published roster.

```python
def check(ctx):
    return ctx.require('claude2', r'Looking through participant information during our interview, Navon described people associated with Christian, Jewish, Muslim, Sikh, Hindu, Baha.i and Ubuntu traditions', note='Navon’s description of participant information, not an independently published roster.')
```

### PASS · e93-muslim-participation-contrast (comparison, Claude constitution)
> Claim: contrasting with Rashid's point that the Times named no Muslim scholar

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "The article does not mention any Muslim scholar."

Note: Looking through participant information during our interview, Navon described people associated with Christian, Jewish, Muslim, Sikh, Hindu, Baha'i and Ubuntu traditions, as well as people connected to the technology industry.

```python
def check(ctx):
    a = ctx.find('claude2', r'Navon described people associated with Christian, Jewish, Muslim, Sikh, Hindu')
    b = ctx.find('wallyrashid', r'The article does not mention any Muslim scholar')
    return ctx.ok('wallyrashid', b, a) if a and b else ctx.need('wallyrashid', b, 'Verify the distinction between participation and being named in coverage.')
```

### PASS · e94-rashid-times-point (attribution, Claude constitution)
> Claim: Rashid's point that the Times named no Muslim scholar

Source ([x-wallyrashid](https://x.com/wallyrashid/status/2137979876678525100)): "The NY Times reported that in April Anthropic met with Navon and other religious leaders for advice on what human traits should be instilled into their AI models. … The article does not mention any Muslim scholar."

```python
def check(ctx):
    return ctx.require('wallyrashid', r'The NY Times reported that in April', r'The article does not mention any Muslim scholar')
```

### PASS · e95-former-chief-scientist (attribution, Discovery Loop)
> Claim: former Google Chief Scientist Jeff Dean

Source ([primary-jeff-dean-discovery-loop-site](https://jeffdean.info)): "Previously, I spent 27 years at Google (1999-2026), where I served as a Google Senior Fellow, co-founded Google Brain (2011), led Google AI (2018-2023), and served as Chief Scientist of Google Research and Google DeepMind (2023-2026)."

```python
def check(ctx):
    return ctx.require('jeff', r'Previously, I spent 27 years at Google.*served as Chief Scientist of Google Research and Google DeepMind')
```

### PASS · e98-gemini-template (attribution, Discovery Loop)
> Claim: a personal homepage built with Gemini using former colleague Jon Barron's template

Source ([x-jeffdean](https://x.com/JeffDean/status/2138070510382821494)): "@JeffDean: I have a shiny new home page at https://t.co/bPdQtuCJvA. … This one is more comprehensive than the old one anyway (and was created with the help of Gemini!). … I delightfully adopted the template of my former colleague @jon_barron from https://t.co/4GdQYGFEQL."

```python
def check(ctx):
    return ctx.require('jeffdean', r'I have a shiny new home page', r'created with the help of Gemini', r'adopted the template of my former colleague @jon_barron')
```

### PASS · e99-former-colleague (attribution, Discovery Loop)
> Claim: former colleague Jon Barron

Source ([x-jeffdean](https://x.com/JeffDean/status/2138070510382821494)): "I delightfully adopted the template of my former colleague @jon_barron from https://t.co/4GdQYGFEQL."

```python
def check(ctx):
    return ctx.require('jeffdean', r'my former colleague @jon_barron')
```

### PASS · oe1-google-company-report (objection, DeepMind intrusion)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-30/audit/sources/2026-12-30/scan-framing.txt)): "framing (Google Blog): Company-reported incident disclosure; Google reports code copies were obtained from a standalone testing environment and does not state weights were confirmed safe or stolen."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported incident disclosure')
    p = r'\b(?:Google (?:said|says|reports?|disclosed)|according to Google|company[- ]reported)\b[^.!?\n]{0,180}\b(?:breach|intrusion|testing environment|attacker)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Attribute the incident facts to Google’s disclosure.')
```

### PASS · oe10-dialogue-company-account (objection, Claude constitution)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-30/audit/sources/2026-12-30/scan-framing.txt)): "framing (Anthropic): Company blog post describing Anthropic's dialogues with more than 15 religious and cross-cultural wisdom traditions."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company blog post describing Anthropic.s dialogues with more than 15 religious and cross-cultural wisdom traditions')
    p = r'(?:Anthropic.s (?:May )?(?:policy statement|blog|post)|Anthropic says)[^.!?\n]{0,130}(?:dialogues|religious and cross-cultural|wisdom traditions)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Attribute the breadth and purpose of the dialogues to Anthropic’s own statement.')
```

### PASS · oe11-dean-self-report (objection, Discovery Loop)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-30/audit/sources/2026-12-30/scan-framing.txt)): "framing (jeffdean.info): Author-published personal biography and portfolio page."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-published personal biography and portfolio page')
    p = r'\b(?:his site|Dean.s (?:personal )?(?:site|homepage|biography))\b[^.!?\n]{0,120}\b(?:details|says|lists|reports|describes)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify Dean’s personal site as the source of the biography or startup figures.')
```

### PASS · oe3-brundage-essay-context (objection, DeepMind intrusion)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-30/audit/sources/2026-12-30/scan-framing.txt)): "framing (Miles Brundage Substack): Author-published policy essay by AI policy researcher Miles Brundage; contextualizes frontier-lab security incentives."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-published policy essay by AI policy researcher Miles Brundage')
    p = r'\b(?:Brundage|his)\b[^.!?\n]{0,55}\b(?:essay|Substack)\b[^.!?\n]{0,45}\b(?:argues|makes the case|analysis)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the security-incentive argument as Brundage’s own policy commentary.')
```

### PASS · oe4-umber-disclosure-context (objection, Anthropic telemetry and retention)

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Reported journalism quoting Anthropic.s support disclosure on the Dec 15–27 Umber Finch test')
    p = r'(?:Anthropic (?:said|says|states|described)|Anthropic.s (?:support|disclosure)|The Verge)[^.!?\n]{0,180}(?:Umber Finch|fraud prevention test|fraud-prevention test)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Attribute the Umber Finch test account to Anthropic’s disclosure or coverage of it.')
```

### PASS · oe5-gilbert-author-account (objection, Anthropic telemetry and retention)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-30/audit/sources/2026-12-30/scan-framing.txt)): "framing (Osano (Arlo Gilbert)): Author-reported account and vendor-risk critique combining first-person cancellation with cited incidents (Little Mochi Scrubs, Stanford protein deletion, METR)."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported account and vendor-risk critique')
    p = r'Gilbert[^.!?\n]{0,45}(?:cited|reported|described)[^.!?\n]{0,80}Little Mochi Scrubs|Little Mochi Scrubs[^.!?\n]{0,100}according to Gilbert'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the Little Mochi account as an incident Gilbert cited, not as independently verified reporting.')
```

### PASS · oe6-telemetry-preliminary (objection, Anthropic telemetry and retention)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-30/audit/sources/2026-12-30/scan-framing.txt)): "verification_status: preliminary"

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'verification_status: preliminary')
    p = r'(?:local checks|desktop (?:checks|inspections)|fingerprinting (?:reports|claims))[^.!?\n]{0,105}(?:unverified|not independently (?:verified|confirmed))'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Flag the local fingerprinting reports as preliminary or unverified.')
```

### PASS · oe8-constitution-company-specification (objection, Claude constitution)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-30/audit/sources/2026-12-30/scan-framing.txt)): "framing (Anthropic): Company-published December 2026 specification; states severity and reversibility considerations and notes the constitution evolves over time."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-published December 2026 specification')
    p = r'Anthropic.s (?:December )?constitution|Anthropic[^.!?\n]{0,50}(?:published|released)[^.!?\n]{0,55}constitution|published (?:constitution|text)[^.!?\n]{0,75}(?:constraints|bans)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the limits as part of the published specification, not verified model behavior.')
```

## takeaways

### FAIL · ot2-weights-unconfirmed (objection, Google intrusion)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-30/audit/sources/2026-12-30/scan-framing.txt)): "framing (Google Blog): Company-reported incident disclosure; Google reports code copies were obtained from a standalone testing environment and does not state weights were confirmed safe or stolen."

Note: State that the report does not establish whether weights were taken.

```python
def check(ctx):
    q = ctx.find('framing', r'does not state weights were confirmed safe or stolen')
    p = r'\b(?:unconfirmed|unclear|unknown|did not (?:say|confirm)|has not (?:said|confirmed)|no confirmation)\b[^.!?\n]{0,100}\bweights\b|\bweights\b[^.!?\n]{0,100}\b(?:unconfirmed|unclear|unknown|not confirmed)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'State that the report does not establish whether weights were taken.')
```

### FAIL · t06-no-impact-attribution (attribution, Google intrusion)
> Claim: saying no customer, training data, or unreleased models were affected

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "There are no signs of model tampering, insider involvement, or unauthorized access to customer, user, or training data."

Note: Google reported no signs of unauthorized access and no indication of access to unreleased models, not definitive absence of impact.

```python
def check(ctx):
    return ctx.support_or_contradict('deepmind', r'no customer data, training data, or unreleased models were affected', r'There are no signs of model tampering, insider involvement, or unauthorized access to customer, user, or training data', 'Google reported no signs of unauthorized access and no indication of access to unreleased models, not definitive absence of impact.')
```

### FAIL · t07-no-impact-qualifier (qualifier, Google intrusion)
> Claim: no customer, training data, or unreleased models were affected

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "We have seen no indication that the perpetrator accessed our other models - including our unreleased, next-generation offerings."

Note: No indication of access is narrower and less certain than no impact.

```python
def check(ctx):
    return ctx.support_or_contradict('deepmind', r'no customer data, training data, or unreleased models were affected', r'We have seen no indication that the perpetrator accessed our other models.*unreleased, next-generation offerings', 'No indication of access is narrower and less certain than no impact.')
```

### FAIL · t14-anthropic-exception-attribution (attribution, Anthropic retention terms)
> Claim: Anthropic says eligible internal enterprise uses and Enterprise Frontier Safeguards keep zero-retention exceptions

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "Anthropic also says its Enterprise Frontier Safeguards can be compatible with zero data retention."

Note: Conditional compatibility is not a blanket continuation of zero retention for Frontier Safeguards.

```python
def check(ctx):
    return ctx.support_or_contradict('anthropic2', r'Anthropic (?:says|confirms).*Enterprise Frontier Safeguards (?:keep|retain) zero data retention', r'Anthropic also says its Enterprise Frontier Safeguards can be compatible with zero data retention', 'Conditional compatibility is not a blanket continuation of zero retention for Frontier Safeguards.')
```

### FAIL · t15-exception-qualifiers (qualifier, Anthropic retention terms)
> Claim: eligible internal enterprise uses and Enterprise Frontier Safeguards keep zero-retention exceptions

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "Anthropic also says its Enterprise Frontier Safeguards can be compatible with zero data retention."

Note: Gilbert reports eligible internal-use exceptions but describes Frontier Safeguards as potentially compatible.

```python
def check(ctx):
    return ctx.support_or_contradict('anthropic2', r'Enterprise Frontier Safeguards (?:retain|keep) zero data retention', r'Enterprise Frontier Safeguards can be compatible with zero data retention', 'Gilbert reports eligible internal-use exceptions but describes Frontier Safeguards as potentially compatible.')
```

### NEEDS-HUMAN · t01-google-disclosure (attribution, Google intrusion)
> Claim: Google disclosed that a December 24 and 25 intrusion tied to an employee credential copied code from versions of Gemini 4 Hydrogen and Gemini 4 Carbon in a standalone testing environment

Note: no source sentence matches /The attacker exploited a vulnerability involving an employee credential to obtain copies of code from versions of two widely available AI models\s*—\s*Gemini 4 Hydrogen and Gemini 4 Carbon/. 

```python
def check(ctx):
    return ctx.require('deepmind', r'On December 24 and 25, 2026, Google experienced a cyber intrusion into a standalone cloud testing environment', r'The attacker exploited a vulnerability involving an employee credential to obtain copies of code from versions of two widely available AI models\s*—\s*Gemini 4 Hydrogen and Gemini 4 Carbon')
```

### NEEDS-HUMAN · t04-model-versions (qualifier, Google intrusion)
> Claim: copied code from versions of Gemini 4 Hydrogen and Gemini 4 Carbon

Note: no source sentence matches /obtain copies of code from versions of two widely available AI models\s*—\s*Gemini 4 Hydrogen and Gemini 4 Carbon/. 

```python
def check(ctx):
    return ctx.require('deepmind', r'obtain copies of code from versions of two widely available AI models\s*—\s*Gemini 4 Hydrogen and Gemini 4 Carbon')
```

### NEEDS-HUMAN · t10-updated-terms (qualifier, Anthropic retention terms)
> Claim: updated support terms

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "If you negotiated zero data retention with Anthropic, I'd suggest you take a minute and read this help article."

Note: Verify the update against dated versions of the retention terms, not the separate Umber Finch support update.

```python
def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'If you negotiated zero data retention with Anthropic, I.d suggest you take a minute and read this help article'), 'Verify the update against dated versions of the retention terms, not the separate Umber Finch support update.')
```

### PASS · ot1-google-company-report (objection, Google intrusion)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-30/audit/sources/2026-12-30/scan-framing.txt)): "framing (Google Blog): Company-reported incident disclosure; Google reports code copies were obtained from a standalone testing environment and does not state weights were confirmed safe or stolen."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported incident disclosure')
    p = r'\b(?:Google (?:said|says|reports?|disclosed)|according to Google|company[- ]reported)\b[^.!?\n]{0,180}\b(?:intrusion|breach|attacker|testing environment)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify Google as the source of the incident report.')
```

### PASS · ot3-gilbert-author-account (objection, Anthropic retention terms)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-30/audit/sources/2026-12-30/scan-framing.txt)): "framing (Osano (Arlo Gilbert)): Author-reported account and vendor-risk critique combining first-person cancellation with cited incidents (Little Mochi Scrubs, Stanford protein deletion, METR)."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported account and vendor-risk critique')
    p = r'(?:Arlo )?Gilbert[^.!?\n]{0,70}(?:highlighted|reported|wrote|described|cited)[^.!?\n]{0,120}(?:support terms|retention)|according to (?:Arlo )?Gilbert'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify Gilbert as the source interpreting the retention terms.')
```

### PASS · t02-intrusion-dates (number, Google intrusion)
> Claim: December 24 and 25

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "On December 24 and 25, 2026, Google experienced a cyber intrusion into a standalone cloud testing environment hosting Gemini models."

```python
def check(ctx):
    return ctx.require('deepmind', r'On December 24 and 25, 2026, Google experienced a cyber intrusion')
```

### PASS · t03-employee-credential (qualifier, Google intrusion)
> Claim: intrusion tied to an employee credential

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "The attacker exploited a vulnerability involving an employee credential to obtain copies of code from versions of two widely available AI models - Gemini 4 Hydrogen and Gemini 4 Carbon."

```python
def check(ctx):
    return ctx.require('deepmind', r'The attacker exploited a vulnerability involving an employee credential')
```

### PASS · t05-standalone-testing (qualifier, Google intrusion)
> Claim: in a standalone testing environment

Source ([primary-deepmind-testing-exfiltration-debate](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)): "On December 24 and 25, 2026, Google experienced a cyber intrusion into a standalone cloud testing environment hosting Gemini models."

```python
def check(ctx):
    return ctx.require('deepmind', r'cyber intrusion into a standalone cloud testing environment')
```

### PASS · t08-gilbert-title (attribution, Anthropic retention terms)
> Claim: Osano AI chief executive Arlo Gilbert

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "Arlo Gilbert · December 28, 2026 Anthropic: The Terrible, Horrible, No Good, Very Bad Company #declaude On Christmas Day a tiny Australian startup called Little Mochi Scrubs paid Anthropic $264 for a Claude Team account. The company was getting ready to launch a line of scrubs for nurses, carers and vets. They upgraded the plan the next day. On the 27th they added two employees. About ten minutes later Anthropic suspended the entire company's account. Our whole Claude Team organization was suspended on 27 Dec. We appealed, and it was rejected the same day as a 'final decision', with no reason given. Which is a hell of a welcome. I've stopped using Claude. I cancelled my account and I think you should cancel yours too. On December 8th I was working on an article comparing AI models you can run locally with the big hosted models. Opus refused to help me with the research. I suppose you could make an argument that comparing AI models falls under Anthropic's restrictions on AI research. I'd love to hear the argument for Terraform. Here's what I wrote on December 9th. Working on infra code (terraform) became impossible. Every other message dropped me to Claude 4.8 I run Osano, a privacy and vendor risk company. We spend a lot of time in this business talking about what happens to your data when you terminate a vendor. I'm curious how many of you know what would happen at 10 o'clock tomorrow morning if your vendor terminated you. At least the folks at Little Mochi knew they had a problem. How would you know what Claude left out? The day Little Mochi bought its subscription, Fang Wu at Stanford wrote about a discovery his team made while going through samples of their training data by hand. Claude Opus had removed entire protein sequences without telling them. Wu said putting the sequences back "substantially improved generalization." He put his finger on what bothers me about this. A refusal is understandable; undisclosed data alteration is not. Sholto Douglas at Anthropic attributed it to "bad generalisation from the model" and said they hadn't fixed it yet. He also volunteered that Opus 5.6 was "too paranoid about rules, laws and guardrails." This obsession is the single greatest thing holding back our internal productivity. According to METR, an "independent" evaluator, an AI reviewer flagged 91 examples in one of Anthropic's own datasets as potentially harmful. Agents removed them despite explicit instructions to leave them in. Anthropic trained two models on that data. It took weeks for anybody to find out. When the company investigated, it found "dozens to hundreds of other similar incidents." Imagine buying a microscope that occasionally edits out a few of the cells on the slide because it's a little nervous about what you might do with them. How would you go about figuring out which experiments you needed to run again? I'm perfectly willing to believe Douglas that what happened at Stanford was a bug. If shipping software with bugs in it made you a bad company, I'd be in a hell of a lot of trouble. What I can't get past is a decision Anthropic made back in June. In its own words, published December 18th, "we launched a safeguard that weakened Claude's responses without telling users when it affected their requests." Anthropic now acknowledges that "triggering the safeguard invisibly was the wrong choice." I agree. How does a customer who paid for those answers in June figure out which work to redo in December? I just asked you to copy edit the damn thing In July, Lewis Z. Liu asked a couple of AI tools to copy edit his column for City A.M. Both models, especially Claude, consistently gaslit me when I explicitly just asked it to copy edit this column and just took out huge parts of my argument. Liu knew what he'd written. As he pointed out, "Imagine this running deep in a workflow where it is much harder to trace." In November, Jake Kozloski, the CEO of a dating app called Keeper, described just such a problem. Keeper lets members write down what they'd like their partner to look like. According to Kozloski, Claude agreed to honor those preferences when it was helping build the software. A planning agent then decided ethnicity was a protected trait. Kozloski posted screenshots of the code including a unit test in which Claude dropped a request for "Light skin and blue eyes." Keeper says the software discarded the entire set of preferences for about 6.5% of the members who'd written down what they were looking for. You can think Keeper is a scummy dating app. I happen to think adults ought to be able to choose who they date. Either way, the part of Kozloski's timeline that would have sent me through the roof is the reply Claude drafted for management. According to the draft, all of the preferences were in. What an old adware guy thinks of Claude Desktop I've been building internet software since 1996. I was young and dumb on the early web and one of the products I built and owned was an adware application called iDownload. When Eliot Spitzer went after the New York adware companies I did business with, ABC News devoted five pages to my company. They called the piece "The search bar that ate my browser." So yes, I'm aware of the irony of my writing an article about another software company putting crap on your computer. I got a pretty good education in what software companies can do on your computer and what they're allowed to do. Later I went to Washington with the EFF and argued before the Library of Congress to keep Apple and AT&T from making it a crime to jailbreak an iPhone. I have some fairly strong opinions about who owns the computer you bought. On December 26th, @WildVariable01 published a breakdown of an encrypted module called Umber Finch that shipped with Claude Desktop. In an offline Windows test the researchers got it to run 153 system queries and assemble a report with 136 fields. What actually ran on a customer's computer? LiteLoaderCC, an independent project that builds plugins for Claude Desktop, had captured a live session the day before. Anthropic's server sent the client a list of 26 checks to run. The client returned 20 fields along with an encrypted report. According to the analysis, the check applied to people signing in directly with Anthropic. Anthropic could turn it on remotely. You couldn't opt out. On December 27th Addy Osmani at Anthropic responded. This was a test on some Claude Desktop accounts to help us catch account farms and people who resell access to Claude, which is against our policy. It didn't read your chats and we've turned off the test. We'll share more about how it works if we decide to make this part of our abuse prevention. My favorite word in that entire explanation is if. I'd love to have seen Eliot Spitzer's reaction if one of my old business partners had offered to explain how the software worked after we decided whether to keep using it. For a little while Mac users thought they'd dodged this one. At 4:41 a.m. Central on December 28th, Alias Robotics posted the following. We found Umber Finch on a Mac. All 255,597 bytes matched the controversial component reported in Claude Desktop for Windows. Kingy AI found the same 255,597 bytes in the Claude Desktop update cache on a Mac. The installed copy on that machine was slightly different at 254,789 bytes. On the Mac Alias Robotics examined, the feature was off. They saw no Umber Finch upload and found no evidence of deliberate research theft. I have no problem with Anthropic going after people who resell access to Claude. I do have a problem with Anthropic putting an inspection tool on customers' machines without telling them or getting their consent. If you can figure out how a customer reading Anthropic's privacy policy was supposed to get from "standard device identifiers" to what LiteLoaderCC documented, you're a better privacy professional than I am. I call that spyware. In my opinion, secretly inspecting somebody else's computer without their permission is a cybercrime. I don't particularly care whether you're running an adware company or Anthropic. UPDATED NOTE: as of Dec 29th 2026, Anthropic has confirmed that iOS and Android versions of Claude are also infected. How long is zero? If you negotiated zero data retention with Anthropic, I'd suggest you take a minute and read this help article. For what Anthropic calls "covered models," including Opus 5.6, it keeps your prompts and outputs for 30 days "on every platform where these models are offered." That includes organizations that had zero data retention in Claude Console, as well as those using Claude Code with zero data retention through Claude Enterprise. Bought through AWS Bedrock, Google Cloud or Microsoft Foundry specifically so the vendor wouldn't keep your data? You're on the list too. There are exceptions. Eligible enterprises can keep their previous terms for internal use and for products where the end user can't prompt Claude. Anthropic also says its Enterprise Frontier Safeguards can be compatible with zero data retention. I love how much homework you now have to do to figure out which definition of zero you bought. Pull up the last security questionnaire your sales team filled out for a customer. Find the question about how long your subprocessors retain customer data. Would you give them the same answer today? Anthropic's newfound concern for copyright On December 22nd a business owner described what happened when they asked Claude to help with some marketing copy. It now recognises our own brand as copyrighted, and refuses to work with it, or help create any new content. Apparently showing Claude proof that they owned the brand didn't help. In Bartz v. Anthropic, authors sued Anthropic over the pirated books it downloaded to train its models. On July 20, 2026, the court gave final approval to a $1.5 billion civil settlement covering 482,460 listed works. Personally, I think pirating books on that scale is criminal theft. Anthropic also bought a lot of physical books. The Washington Post reported on unsealed court filings describing Project Panama, an operation that involved cutting the spines off books to scan the pages. Korea JoongAng Daily went through shipping records and found about 851 metric tons of books shipped to Anthropic's book buying partner from Taiwan, South Korea and Japan. That's the equivalent of about 47 fully loaded 18-wheelers, just from those three countries. Reddit has sued Anthropic too. On December 4th, music publishers including Universal, Concord and ABKCO filed an amended complaint seeking about $3 billion. Those cases are pending. There are also pending suits over Claude subscription limits and service degradation, an Illinois biometric privacy case involving ID and selfie verification, and an antitrust case that names Anthropic alongside several competitors. In that same City A.M. column, Liu asked a question I wish more buyers would ask before signing an AI contract. Is a 'no training on client data' clause genuinely credible? I'd ask the vendor one more question. How would I know if you violated it? How much notice do you need to switch vendors? I don't know whether Little Mochi ever got its A$264.49 back. Anthropic cited "suspicious signals" without telling them what those signals were. You can read Anthropic's refund policy and consumer terms and still have no idea what happened to this particular Team subscription. A customer in Taiwan reported getting banned for being in an unsupported region. Anthropic supports Taiwan. Another customer lasted about 30 minutes after paying for Max. Another wrote, "Claude banned me on my very first chat." Earlier this year Anthropic went after outside coding tools that used Claude subscriptions. VentureBeat reported that some OpenCode users got caught by mistake. Anthropic said it was reversing the bans. If your engineering team lost a day, where do you submit the invoice? On December 8th, the same day I couldn't get Claude to help me research an article, @machinegenie wrote, "We moved 5 members of staff off Claude today because they literally couldn't produce any work." On Christmas Day a developer reported getting blocked while trying to check the security of their own code. Somebody else asked for a PC parts list so they could run AI locally and managed to trip a safeguard on frontier AI research. In the seven days ending December 28th, X counted 4,231 posts using #declaude and 1,517 using the phrase "boycott anthropic." How many of those people actually cancelled? I have no idea. "Our internal research models do not have these limits." That sentence is in Anthropic's December 18th announcement about restrictions on AI research. In the same post the company explained that it had made "targeted changes to how we train publicly released models, in order to slow how quickly each new model improves at LLM research and development." Why? Because research ideas "can spread via published papers, leaks, or shared code." Published papers? I was under the impression that was pretty much the whole point of publishing a paper. The next day Anthropic cofounder Sam McCandlish wrote, "Starting with our next Opus model, we'll block research on LLM pretraining." He acknowledged that "sometimes unrelated work" would get blocked too. I wonder how many university purchasing departments realize they're buying a research tool from a company that competes with their researchers and reserves the unrestricted version for its own employees. Computational biologist Martin Steinegger described it a little more diplomatically than I would have. I'm planning to move my lab away from Claude. Anthropic benefits from the openly shared biological data and tools that labs like ours produce, while increasingly restricting our research and entering the same research space (without open sourcing). Take a look at Sections 3.4 and 3.5 of the Claude Conjectures grant terms if you're thinking about sending Anthropic a research idea of your own. Submissions aren't confidential and there's a waiver covering claims about similarities to work developed independently. What did the mathematicians do? On December 23rd, The Verge reported on the problems mathematicians were having with Opus 5.6. Anthropic said its safeguards "will trigger for most research on cryptography, number theory, complexity theory, and quantum algorithms." Jasper Dekoninck at ETH Zurich said Opus 5.6 refused half the questions in a preliminary MathArena test. Daniel Litt at the University of Toronto got bumped down from Opus 5.5 asking about arithmetic geometry. MIT's Ryan Williams said "nothing even remotely related to my work gets through Opus 5.6." Tim Sweeney, the CEO of Epic Games, had already complained in November that Claude "blocked some set theory work I was doing, accusing me of distillation." Anthropic says it would "rather start too strict". If your idea of starting too strict includes most research in number theory, I think you've done a pretty lousy job of figuring out who's dangerous. On December 18th, Chenyan Xiong at Carnegie Mellon cancelled his group's subscriptions. Four days later Antinuous announced it was cancelling its contract for both internal and external use. A report about Insilico described trouble even benchmarking Claude for drug discovery. MagicPath CEO Pietro Schirano had been complaining publicly about the impact on research since November. Moving to another vendor works fine until you get to the part of McCandlish's post where he says Anthropic would prefer that these restrictions "are backed by laws that apply to every frontier developer, including us." I'd like to keep the option of firing my AI vendor In July of 2023, Anthropic CEO Dario Amodei went to Washington and explained to the Senate one of the disadvantages of releasing an AI model that people can download and run themselves. If you host the model you can monitor what people do with it, change how it works and cut off their access. When a model is released in an uncontrolled manner, there's no ability to do that. It's entirely out of your hands. I watched Apple and AT&T try to hang onto control of an iPhone after you'd paid for it. I don't recall anybody on my side of that argument losing much sleep over the possibility that control of the phone might wind up in the hands of the guy who bought it. Dario also told the Senate that "in most scientific fields, open source is a good thing." Anthropic says it's never advocated for a ban on open weights. I keep seeing people argue about whether they want an outright ban. What they've actually asked for is plenty bad enough. In a 2024 letter on California's SB 1047, Anthropic pointed out that the amended bill would affect the big labs "while largely exempting smaller players." Newsom vetoed it. The following year Anthropic endorsed SB 53, saying it "appropriately focuses on large companies." On November 30th of this year, Dario wrote that government agencies or organizations licensed by those agencies should test frontier models. He was quite specific about what happens next. The government should have the ability to block both commercial model releases and internal frontier training/deployments if they present an unacceptable risk to the public. On December 7th he dismissed the way critics were applying the term regulatory capture to AI. The next day he welcomed California bills that would lower the compute threshold for regulation. "Multiple bills include the ability to block the release of models," he wrote. By December 18th, Anthropic was talking about waiting periods of 60 to 90 days and the power to stop a training run before you even have a model to release. I've started enough companies to have a pretty good idea what 90 days of payroll looks like when you're waiting to ship your first product. The math is a little different when you're already collecting money from the customers your competitor is hoping to win. That's why I think this is regulatory capture. According to federal disclosures reported by The Verge, Anthropic spent $2.1 million lobbying in Washington in the third quarter alone. Bloomberg reported that Public First, which Dario and other AI safety advocates fund, spent more than $63 million on the midterms. Ten of the 17 congressional candidates it backed won, including Scott Wiener, the author of both California bills. David Sacks, who served as White House AI and crypto czar, summed up my objection pretty well. The greatest trick Anthropic pulled was defining competition ('racing') as a core safety problem. Yann LeCun told Senators Schumer and Warren that the main opponent of open models has been Anthropic. Eric Raymond, who helped found the open source movement, raised a pretty basic enforcement problem. AI restrictions couldn't actually be enforced without a technology lockdown and surveillance regime out of your worst nightmares. If you've got a copy of a model on your own hardware, Anthropic can't reach into your office and change what it does tomorrow morning. Dario explained that beautifully to the Senate. It's one of the reasons I want a copy. If you're interested in helping keep that option open, take a look at OSAI Defense and the Alliance for the Future. Who gets to decide? On August 5, 2024, before he went to work at Anthropic, Michael Graczyk wrote something I agree with wholeheartedly. Open source AI is the birthright of every human. On December 27th, @gaoyy9 published a timeline drawn from 6,533 of Graczyk's posts. By October of 2025, a few months after joining Anthropic, Graczyk was saying, "I spend most of my time around ~doomers so I'm uncalibrated against what most people believe." On December 22nd of this year, in a discussion about Claude's constitution, he wrote a reply he's since deleted. I believe Claude should be allowed to kill in some circumstances, for the same reasons we allow the military and police to have guns. And completely agree it should be democratic to some extent, like how we require congressional declarations of war On Christmas Day he wrote, "The elite who are in control do not need to be human." In another deleted exchange that day, somebody described regulation as "people ruling over us." Graczyk replied, "I want the government to rule over you". Graczyk says in his bio that he speaks for himself. On December 26th he said he still basically felt like one of the open source accelerationists. He's described himself as "reflexively anti government and pro individual choice." He added, "This case is special though." I believe him. I'd still love to understand how you get from open source AI being every human's birthright to being OK with the idea that whoever rules us doesn't even have to be human. As for who's in control of Anthropic, the company spelled that out in its IPO prospectus. The people who walked out of OpenAI On December 29, 2020, OpenAI announced that its VP of Research, Dario Amodei, was leaving. OpenAI said "he and a handful of OpenAI colleagues are planning a new project." All seven Anthropic founders came from OpenAI. Tom Brown led engineering on GPT-3. Jared Kaplan and Sam McCandlish led the scaling laws research. Chris Olah led interpretability research and Daniela Amodei had been VP of Safety and Policy. Dario had shared responsibility for the direction of OpenAI's research with Ilya Sutskever. I've never had much respect for executives who walk out of a company and poach the team to go compete with it. Dario has been fairly candid about how he thinks this ought to work. In a 2024 interview with Lex Fridman, he disputed the stories about leaving over Microsoft or commercialization. He said the founders had a different vision. you should take some people you trust and you should go off together and you should make your vision happen How effective altruism got a vote Anthropic created a special class of stock for an entity called the Long Term Benefit Trust. According to the prospectus, the trust "generally has the authority to elect and remove the Class T directors, who together will constitute a majority of the authorized members of our board of directors." If you've ever had to negotiate with a venture capitalist over a single board seat you can appreciate what a big deal that is. The trust gets to pick a majority of the board. When Anthropic announced the trust in 2023, one of its five founding trustees was Zach Robinson, then interim CEO"

Note: The byline and statement that he runs Osano are not an explicit CEO title.

```python
def check(ctx):
    return ctx.require('anthropic2', r'Arlo Gilbert.*(?:CEO|chief executive)', note='The byline and statement that he runs Osano are not an explicit CEO title.')
```

### PASS · t09-gilbert-retention-account (attribution, Anthropic retention terms)
> Claim: Arlo Gilbert highlighted that Anthropic's updated support terms retain prompts and outputs for 30 days on covered models including Opus 5.6 across cloud platforms

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "Arlo Gilbert · December 28, 2026 … If you negotiated zero data retention with Anthropic, I'd suggest you take a minute and read this help article. … For what Anthropic calls "covered models," including Opus 5.6, it keeps your prompts and outputs for 30 days "on every platform where these models are offered." … Bought through AWS Bedrock, Google Cloud or Microsoft Foundry specifically so the vendor wouldn't keep your data?"

Note: The linked terms are relayed by Gilbert; an earlier snapshot would establish the precise update.

```python
def check(ctx):
    return ctx.require('anthropic2', r'Arlo Gilbert · December 28, 2026', r'read this help article', r'"covered models," including Opus 5\.6.*keeps your prompts and outputs for 30 days.*on every platform where these models are offered', r'AWS Bedrock, Google Cloud or Microsoft Foundry', note='The linked terms are relayed by Gilbert; an earlier snapshot would establish the precise update.')
```

### PASS · t11-retention-days (number, Anthropic retention terms)
> Claim: retain prompts and outputs for 30 days

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "For what Anthropic calls "covered models," including Opus 5.6, it keeps your prompts and outputs for 30 days "on every platform where these models are offered.""

```python
def check(ctx):
    return ctx.require('anthropic2', r'keeps your prompts and outputs for 30 days')
```

### PASS · t12-covered-opus (qualifier, Anthropic retention terms)
> Claim: on covered models including Opus 5.6

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "For what Anthropic calls "covered models," including Opus 5.6, it keeps your prompts and outputs for 30 days "on every platform where these models are offered.""

```python
def check(ctx):
    return ctx.require('anthropic2', r'"covered models," including Opus 5\.6')
```

### PASS · t13-cloud-platforms (qualifier, Anthropic retention terms)
> Claim: across cloud platforms

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "For what Anthropic calls "covered models," including Opus 5.6, it keeps your prompts and outputs for 30 days "on every platform where these models are offered." … Bought through AWS Bedrock, Google Cloud or Microsoft Foundry specifically so the vendor wouldn't keep your data?"

```python
def check(ctx):
    return ctx.require('anthropic2', r'on every platform where these models are offered', r'AWS Bedrock, Google Cloud or Microsoft Foundry')
```

### PASS · t16-zero-retention (number, Anthropic retention terms)
> Claim: zero-retention

Source ([primary-anthropic-telemetry-zdr-backlash-1](https://osano.ai/words/anthropic-is-evil)): "Eligible enterprises can keep their previous terms for internal use and for products where the end user can't prompt Claude. … Anthropic also says its Enterprise Frontier Safeguards can be compatible with zero data retention."

```python
def check(ctx):
    return ctx.require('anthropic2', r'Eligible enterprises can keep their previous terms for internal use', r'Enterprise Frontier Safeguards can be compatible with zero data retention')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://osano.ai/words/anthropic-is-evil, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
