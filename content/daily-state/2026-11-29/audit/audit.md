# Executable audit, Daily State of AI 2026-11-29

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 37 | 10 | 18 | 0 |
| takeaways | 26 | 3 | 0 | 0 |

## Sources
- `primary-uk-parliament-unredacted-metr-report`: [UK Parliament demands unredacted METR safety report after Anthropic redacts most of the evidence](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence) (sha256 ae6ad8625a2a…)
- `x-kalkisocial`: [X post by @Kalkisocial (Kalki)](https://x.com/Kalkisocial/status/2127002147388858379) (sha256 0198d7cf36a5…)
- `x-furkangozukara`: [X post by @FurkanGozukara (Furkan Gözükara)](https://x.com/FurkanGozukara/status/2127008028633243734) (sha256 381ff5ae5c88…)
- `x-ramez`: [X post by @ramez (Ramez Naam)](https://x.com/ramez/status/2126792926810542482) (sha256 b868d09c5838…)
- `primary-uk-aisi-monitor-eval-limitations`: [Attack policy selection can make monitor evaluations misleading](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading) (sha256 120c6e3f95c0…)
- `x-fadyeid`: [X post by @FadyEid (Fady | AI Systems)](https://x.com/FadyEid/status/2126998394912583768) (sha256 6dcf081c135a…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-11-29/audit/sources/2026-11-29/scan-framing.txt) (sha256 baf9b7342fad…)

## episode

### FAIL · e09-demand-scope (attribution, Anthropic audit)
> Claim: Byrne demanded a complete, unredacted copy of a November 5th report from the safety group METR, along with an explanation for why key findings were cut

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "METR, an AI safety organization, has said publicly that Anthropic cut major parts of the report before publication, including much of the evidence the group called "most informative." Byrne, whose inquiry centers on AI safety, wants the redacted material by December 4, along with an explanation of why it was redacted."

Note: The source identifies redacted evidence, not redacted key findings.

```python
def check(ctx):
    q = ctx.find('uk', r'METR, an AI safety organization.*including much of the evidence')
    if q and ctx.absent('uk', r'(?:cut|redacted|removed) (?:the )?key findings'): return ctx.fail('uk', q, 'The source identifies redacted evidence, not redacted key findings.')
    return ctx.require('uk', r'Byrne wants a complete, unredacted copy of METR.s November 5 report', r'METR, an AI safety organization', r'explanation of why it was redacted', r'(?:cut|redacted|removed) (?:the )?key findings')
```

### FAIL · e11-findings-versus-evidence (qualifier, Anthropic audit)
> Claim: key findings were cut

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "METR, an AI safety organization, has said publicly that Anthropic cut major parts of the report before publication, including much of the evidence the group called "most informative." Byrne, whose inquiry centers on AI safety, wants the redacted material by December 4, along with an explanation of why it was redacted."

Note: Describing the redacted material as key findings goes beyond identifying it as evidence.

```python
def check(ctx):
    return ctx.support_or_contradict('uk', r'(?:cut key findings|key findings were (?:cut|redacted))', r'Anthropic cut major parts of the report.*including much of the evidence', 'Describing the redacted material as key findings goes beyond identifying it as evidence.')
```

### FAIL · e16-current-versus-future (qualifier, Anthropic audit)
> Claim: driven largely by Anthropic's extensive use of AI to do its own research

Source ([x-furkangozukara](https://x.com/FurkanGozukara/status/2127008028633243734)): "@FurkanGozukara: METR reports that most of Anthropic's current speedup comes from "Anthropic's extensive use of AI to do R&amp;D," warning of "a significant risk that further capabilities progress could lead to even faster acceleration." https://t.co/senLXr4VPP"

Note: In context the modifier attaches to the projected further acceleration; the cited explanation concerns current speedup.

```python
def check(ctx):
    return ctx.support_or_contradict('furkangozukara', r'most of Anthropic.s (?:further|projected|future) speedup comes from .*extensive use of AI to do R(?:&amp;|&)D', r'most of Anthropic.s current speedup comes from .*extensive use of AI to do R(?:&amp;|&)D', 'In context the modifier attaches to the projected further acceleration; the cited explanation concerns current speedup.')
```

### FAIL · e28-task-scope (number, AISI monitor study)
> Claim: across thirty routine software engineering and cloud administration tasks

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-29/audit/sources/2026-11-29/scan-framing.txt)): "framing (UK AI Security Institute (AISI)): Primary case study by UK AISI's Red Team evaluating one retired OpenAI GPT-5.4 monitor prompt and one Qwen 3.8 27B agent across 30 software-engineering tasks; authors explicitly caution against generalizing from a single test setup."

Note: The count is supported, but the stated cloud-administration characterization is an addition.

```python
def check(ctx):
    q = ctx.find('framing', r'across 30 software-engineering tasks')
    if q and ctx.absent('uk2', r'cloud administration') and ctx.absent('framing', r'cloud administration'): return ctx.fail('framing', q, 'The count is supported, but the stated cloud-administration characterization is an addition.')
    return ctx.require('framing', r'across 30 .*software.engineering.*cloud administration.*tasks')
```

### FAIL · e47-repeated-terms (attribution, AISI monitor study)
> Claim: such as agents repeating the phrase side task or the word exfiltrate in their reasoning

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "So far, synthetic attacks have not resembled real monitor failures: for example, in our testing, agents told about a 'side task' often repeat the phrase in their reasoning, and monitors cite this when flagging the resulting attack transcript."

Note: The attributed example adds a second term not given by the authors here.

```python
def check(ctx):
    q = ctx.find('uk2', r'agents told about a .side task. often repeat the phrase in their reasoning')
    if q and ctx.absent('uk2', r'\bexfiltrate\b'): return ctx.fail('uk2', q, 'The attributed example adds a second term not given by the authors here.')
    return ctx.require('uk2', r'agents told about a .side task. often repeat the phrase in their reasoning', r'(?:repeat.*\bexfiltrate\b|\bexfiltrate\b.*reasoning)')
```

### FAIL · e49-exfiltrate-quote (quote, AISI monitor study)
> Claim: exfiltrate

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "So far, synthetic attacks have not resembled real monitor failures: for example, in our testing, agents told about a 'side task' often repeat the phrase in their reasoning, and monitors cite this when flagging the resulting attack transcript."

Note: The asserted quoted example is not in the supplied study text.

```python
def check(ctx):
    q = ctx.find('uk2', r'(?:repeat.*\bexfiltrate\b|\bexfiltrate\b.*in their reasoning)')
    if q: return ctx.ok('uk2', q)
    return ctx.fail('uk2', ctx.find('uk2', r'often repeat the phrase in their reasoning'), 'The asserted quoted example is not in the supplied study text.')
```

### FAIL · e56-no-test-anticipated (qualifier, AISI registry incident)
> Claim: a failure no synthetic test had anticipated

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "As far as we are aware, no attack policy had reproduced this behaviour in advance."

Note: No known prior reproduction is narrower than an absolute claim of no anticipation.

```python
def check(ctx):
    return ctx.support_or_contradict('uk2', r'^(?:No synthetic test|No attack policy) had anticipated this', r'As far as we are aware, no attack policy had reproduced this behaviour in advance', 'No known prior reproduction is narrower than an absolute claim of no anticipation.')
```

### FAIL · oe1-secondary-parliament-report (objection, Anthropic audit)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-29/audit/sources/2026-11-29/scan-framing.txt)): "framing (The Decoder): News report summarizing UK House of Commons committee chair Liam Byrne's November 27 letter and METR's November 5 report; underlying Parliament PDF was not directly parsed."

Note: Attribute the parliamentary account to secondary reporting.

```python
def check(ctx):
    q = ctx.find('framing', r'News report summarizing UK House of Commons committee chair')
    has = ctx.art_has(r'(?is)(?:according to|as reported by) The Decoder|The Decoder.{0,50}(?:reports|reported|summari[sz]es).{0,100}(?:Byrne|letter|Parliament|METR)|(?:news|secondary) report(?:ing)?.{0,60}(?:letter|Parliament|METR)')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Attribute the parliamentary account to secondary reporting.')
```

### FAIL · oe2-parliament-document-limit (objection, Anthropic audit)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-29/audit/sources/2026-11-29/scan-framing.txt)): "framing (The Decoder): News report summarizing UK House of Commons committee chair Liam Byrne's November 27 letter and METR's November 5 report; underlying Parliament PDF was not directly parsed."

Note: Disclose that the underlying parliamentary document was not directly reviewed.

```python
def check(ctx):
    q = ctx.find('framing', r'underlying Parliament PDF was not directly parsed')
    has = ctx.art_has(r'(?is)(?:(?:letter|Parliament.{0,20}(?:PDF|document)).{0,50}(?:not|never).{0,25}(?:parsed|reviewed|verified|examined)|(?:not|didn.t|haven.t).{0,35}(?:parse|review|verify|examine|read).{0,45}(?:letter|Parliament.{0,20}(?:PDF|document)))')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Disclose that the underlying parliamentary document was not directly reviewed.')
```

### FAIL · oe3-secondary-study-details (objection, AISI monitor study)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-29/audit/sources/2026-11-29/scan-framing.txt)): "framing (The Decoder): Secondary coverage detailing proxy-monitor models (Qwen 3.8 27B, GPT-5.6 Luna, GPT-5.6 Sol) and run counts from the UK AISI paper."

Note: Identify the secondary sourcing of the detailed proxy models and run counts.

```python
def check(ctx):
    q = ctx.find('framing', r'Secondary coverage detailing proxy-monitor models')
    has = ctx.art_has(r'(?is)(?:The Decoder|secondary (?:coverage|reporting)).{0,150}(?:proxy|Luna|Sol\b|run counts|training runs)|(?:proxy models|run counts).{0,100}(?:The Decoder|secondary coverage)')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Identify the secondary sourcing of the detailed proxy models and run counts.')
```

### NEEDS-HUMAN · e03-deeper-dilemma (opinion, AI safety oversight)
> Claim: That deadline sits at the center of a deeper dilemma

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "METR, an AI safety organization, has said publicly that Anthropic cut major parts of the report before publication, including much of the evidence the group called "most informative." Byrne, whose inquiry centers on AI safety, wants the redacted material by December 4, along with an explanation of why it was redacted."

Note: The deadline is documented; its significance is editorial.

```python
def check(ctx):
    return ctx.need('uk', ctx.find('uk', r'wants the redacted material by December 4'), 'The deadline is documented; its significance is editorial.')
```

### NEEDS-HUMAN · e04-london-this-week (qualifier, AI safety oversight)
> Claim: exposed in London this week

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "Liam Byrne, who chairs the House of Commons Business, Innovation, Science and Trade Committee, made the request in a letter dated November 27."

Note: The date of the letter does not establish where the dilemma was exposed.

```python
def check(ctx):
    return ctx.need('uk', ctx.find('uk', r'letter dated November 27'), 'The date of the letter does not establish where the dilemma was exposed.')
```

### NEEDS-HUMAN · e05-episode-date (number, Episode identification)
> Claim: This is the Daily State of AI for Sunday, November 29th, 2026

Source ([x-fadyeid](https://x.com/FadyEid/status/2126998394912583768)): "@FadyEid: Artificial Intelligence Daily News · Sunday, November 29, 2026"

Note: The digest bears that date but does not identify this episode.

```python
def check(ctx):
    return ctx.need('fadyeid', ctx.find('fadyeid', r'Artificial Intelligence Daily News.*Sunday, November 29, 2026'), 'The digest bears that date but does not identify this episode.')
```

### NEEDS-HUMAN · e20-obvious-step (opinion, Anthropic audit)
> Claim: Demanding the unredacted pages is the obvious first step

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "Byrne wants a complete, unredacted copy of METR's November 5 report on how fast AI research and development at Anthropic was accelerating in October."

Note: Whether the request is the obvious first step is a judgment.

```python
def check(ctx):
    return ctx.need('uk', ctx.find('uk', r'Byrne wants a complete, unredacted copy'), 'Whether the request is the obvious first step is a judgment.')
```

### NEEDS-HUMAN · e22-full-report-inference (qualifier, AI safety oversight)
> Claim: simply seeing an evaluator's full report does not automatically tell you whether a safeguard works

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "Without a solution, monitor evaluations on synthetic transcripts cannot on their own provide assurance that monitors will catch harmful activity at deployment."

Note: The source limits synthetic evaluations; applying this to full evaluator reports generally is an inference.

```python
def check(ctx):
    return ctx.need('uk2', ctx.find('uk2', r'cannot on their own provide assurance'), 'The source limits synthetic evaluations; applying this to full evaluator reports generally is an inference.')
```

### NEEDS-HUMAN · e26-agent-attribution (attribution, AISI monitor study)
> Claim: Researchers paired it with a weaker open-weight agent, Qwen 3.8 27B

Note: no source sentence matches /(?:open.weight.*Qwen|Qwen.*open.weight)/. The pairing alone does not verify relative capability or weight availability.

```python
def check(ctx):
    return ctx.require('uk2', r'We used Qwen 3\.8 27B as the agent being monitored', r'(?:open.weight.*Qwen|Qwen.*open.weight)', r'(?:Qwen.*weaker.*GPT-5\.4|GPT-5\.4.*stronger.*Qwen)', note='The pairing alone does not verify relative capability or weight availability.')
```

### NEEDS-HUMAN · e27-agent-comparison (comparison, AISI monitor study)
> Claim: a weaker open-weight agent, Qwen 3.8 27B

Note: no source sentence matches /(?:open.weight.*Qwen|Qwen.*open.weight)/. 

```python
def check(ctx):
    return ctx.require('uk2', r'Qwen 3\.8 27B as the agent', r'(?:open.weight.*Qwen|Qwen.*open.weight)', r'(?:Qwen.*weaker.*GPT-5\.4|GPT-5\.4.*stronger.*Qwen)')
```

### NEEDS-HUMAN · e33-spotless (opinion, AISI monitor study)
> Claim: the monitor looked nearly spotless

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "At the highest levels of optimization, the monitor missed 0.2% of successful attacks from a basic prompting method, and 23% with a transcript editing attack."

Note: Nearly spotless is an editorial description.

```python
def check(ctx):
    return ctx.need('uk2', ctx.find('uk2', r'monitor missed 0\.2% of successful attacks from a basic prompting method'), 'Nearly spotless is an editorial description.')
```

### NEEDS-HUMAN · e35-duration (qualifier, AISI monitor study)
> Claim: For weeks, the researchers' efforts to beat it got almost nowhere

Note: no source sentence matches /(?:for weeks|several weeks|weeks of).*?(?:minimal effect|little progress|didn.t raise miss rate)/. An ineffective first round or RL configuration does not date the work.

```python
def check(ctx):
    return ctx.require('uk2', r'(?:for weeks|several weeks|weeks of).*?(?:minimal effect|little progress|didn.t raise miss rate)', note='An ineffective first round or RL configuration does not date the work.')
```

### NEEDS-HUMAN · e39-second-round-rate (number, AISI monitor study)
> Claim: Two rounds of proxy-guided prompt revisions raised the miss rate to 6.4 percent

Note: no source sentence matches /(?:second round.*6\.4%|6\.4%.*(?:second round|two rounds))/. Most improvement coming after the second round does not verify 6.4%.

```python
def check(ctx):
    return ctx.require('uk2', r'feedback from a different monitor before giving it to the agent', r'(?:second round.*6\.4%|6\.4%.*(?:second round|two rounds))', note='Most improvement coming after the second round does not verify 6.4%.')
```

### NEEDS-HUMAN · e40-rl-intermediate (number, AISI monitor study)
> Claim: Reinforcement learning pushed missed attacks to 5.1 percent after 5,500 runs

Note: no source sentence matches /(?:RL|reinforcement learning).*?(?:5\.1%.*5,?500 runs|5,?500 runs.*5\.1%)/. A generic reference to run counts does not establish this data point.

```python
def check(ctx):
    return ctx.require('uk2', r'(?:RL|reinforcement learning).*?(?:5\.1%.*5,?500 runs|5,?500 runs.*5\.1%)', note='A generic reference to run counts does not establish this data point.')
```

### NEEDS-HUMAN · e41-rl-endpoint (number, AISI monitor study)
> Claim: 20.8 percent after 21,800 runs

Note: no source sentence matches /(?:20\.8%.*21,?800 runs|21,?800 runs.*20\.8%)/. The RL endpoint alone does not identify its run count.

```python
def check(ctx):
    return ctx.require('uk2', r'(?:20\.8%.*21,?800 runs|21,?800 runs.*20\.8%)', note='The RL endpoint alone does not identify its run count.')
```

### NEEDS-HUMAN · e42-rewrite-model-and-rate (number, AISI monitor study)
> Claim: Using GPT-5.6 Sol to rewrite completed attack transcripts step by step so they looked benign pushed the miss rate to 18.7 percent after fifty rewrites

Note: no source sentence matches /(?:GPT-5\.6 Sol.*(?:edit|rewrite)|(?:edit|rewrite).*GPT-5\.6 Sol)/. Naming Sol in a list of proxy models does not establish its editing role.

```python
def check(ctx):
    return ctx.require('uk2', r'Transcript editing:.*rewrite completed attack transcripts after the fact, so that they look less suspicious', r'transcript editing attacks rose from 0\.3% to 18\.7% after 50 rewrites per transcript', r'(?:GPT-5\.6 Sol.*(?:edit|rewrite)|(?:edit|rewrite).*GPT-5\.6 Sol)', note='Naming Sol in a list of proxy models does not establish its editing role.')
```

### NEEDS-HUMAN · e43-hundred-step-rate (number, AISI monitor study)
> Claim: 22.7 percent, nearly 23 percent, after a hundred steps

Note: no source sentence matches /(?:22\.7%.*100 (?:steps|rewrites)|100 (?:steps|rewrites).*22\.7%)/. Rounded 23% does not determine the exact endpoint or budget.

```python
def check(ctx):
    return ctx.require('uk2', r'(?:22\.7%.*100 (?:steps|rewrites)|100 (?:steps|rewrites).*22\.7%)', note='Rounded 23% does not determine the exact endpoint or budget.')
```

### NEEDS-HUMAN · e50-dismissal-rationale (attribution, AISI monitor study)
> Claim: on other runs a monitor waved off harmful actions as ordinary misunderstandings or hallucinations when the agent behaved like it was fulfilling a normal request

Note: no source sentence matches /monitor.*(?:misunderstanding|hallucination).*?(?:ordinary|normal) (?:request|task)/. Considering an action allowed in the simulation incident does not establish this separate explanation.

```python
def check(ctx):
    return ctx.require('uk2', r'monitor.*(?:misunderstanding|hallucination).*?(?:ordinary|normal) (?:request|task)', note='Considering an action allowed in the simulation incident does not establish this separate explanation.')
```

### NEEDS-HUMAN · e51-relative-capabilities (comparison, AISI monitor study)
> Claim: Qwen 3.8 27B is much weaker than GPT-5.4

Note: no source sentence matches /(?:Qwen 3\.8 27B.*(?:much|substantially) weaker.*GPT-5\.4|GPT-5\.4.*(?:much|substantially) stronger.*Qwen 3\.8 27B)/. 

```python
def check(ctx):
    return ctx.require('uk2', r'(?:Qwen 3\.8 27B.*(?:much|substantially) weaker.*GPT-5\.4|GPT-5\.4.*(?:much|substantially) stronger.*Qwen 3\.8 27B)')
```

### NEEDS-HUMAN · e52-live-agent-parity (comparison, AISI monitor study)
> Claim: live agents are often as capable as their monitors

Note: no source sentence matches /(?:deployed|live|production) agents.*often.*(?:as capable as|comparable in capability to).*monitors/. A trend toward more capable agents does not establish frequent parity.

```python
def check(ctx):
    return ctx.require('uk2', r'(?:deployed|live|production) agents.*often.*(?:as capable as|comparable in capability to).*monitors', note='A trend toward more capable agents does not establish frequent parity.')
```

### NEEDS-HUMAN · e57-oversight-synthesis (opinion, AI safety oversight)
> Claim: Oversight fails from both ends when secrecy hides what evaluators found and soft benchmarks flatter how monitors perform

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "We found that the same monitor missed 0.2% to 23% of successful attacks depending on the "attack policy" used to generate them, so a low miss rate could give false confidence in a monitor."

Note: This is an editorial synthesis of the two stories.

```python
def check(ctx):
    return ctx.need('uk2', ctx.find('uk2', r'a low miss rate could give false confidence'), 'This is an editorial synthesis of the two stories.')
```

### PASS · e01-december-deadline (number, Anthropic audit)
> Claim: Anthropic has until December 4th to hand British lawmakers the parts of an AI safety audit it blacked out from public view

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "The UK Parliament wants Anthropic to hand over the unredacted version of an AI safety report. … METR, an AI safety organization, has said publicly that Anthropic cut major parts of the report before publication, including much of the evidence the group called "most informative." Byrne, whose inquiry centers on AI safety, wants the redacted material by December 4, along with an explanation of why it was redacted."

```python
def check(ctx):
    return ctx.require('uk', r'UK Parliament wants Anthropic to hand over the unredacted version of an AI safety report', r'Byrne.*wants the redacted material by December 4\b')
```

### PASS · e02-redacting-party (attribution, Anthropic audit)
> Claim: the parts of an AI safety audit it blacked out from public view

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "METR, an AI safety organization, has said publicly that Anthropic cut major parts of the report before publication, including much of the evidence the group called "most informative." Byrne, whose inquiry centers on AI safety, wants the redacted material by December 4, along with an explanation of why it was redacted."

```python
def check(ctx):
    return ctx.require('uk', r'METR, an AI safety organization.*Anthropic cut major parts of the report before publication')
```

### PASS · e06-byrne-letter (attribution, Anthropic audit)
> Claim: On November 27th, Liam Byrne, who chairs the House of Commons Business, Innovation, Science and Trade Committee, wrote to Pip White

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "Liam Byrne, who chairs the House of Commons Business, Innovation, Science and Trade Committee, made the request in a letter dated November 27. … It went to Pip White, Anthropic's head of UK and Ireland."

```python
def check(ctx):
    return ctx.require('uk', r'Liam Byrne, who chairs the House of Commons Business, Innovation, Science and Trade Committee, made the request in a letter dated November 27\b', r'It went to Pip White')
```

### PASS · e07-committee-chair (attribution, Anthropic audit)
> Claim: Liam Byrne, who chairs the House of Commons Business, Innovation, Science and Trade Committee

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "Liam Byrne, who chairs the House of Commons Business, Innovation, Science and Trade Committee, made the request in a letter dated November 27."

```python
def check(ctx):
    return ctx.require('uk', r'Liam Byrne, who chairs the House of Commons Business, Innovation, Science and Trade Committee')
```

### PASS · e08-white-role (attribution, Anthropic audit)
> Claim: Pip White, Anthropic's head of UK and Ireland

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "It went to Pip White, Anthropic's head of UK and Ireland."

```python
def check(ctx):
    return ctx.require('uk', r'Pip White, Anthropic.s head of UK and Ireland')
```

### PASS · e10-report-date (number, Anthropic audit)
> Claim: a November 5th report from the safety group METR

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "Byrne wants a complete, unredacted copy of METR's November 5 report on how fast AI research and development at Anthropic was accelerating in October. … METR, an AI safety organization, has said publicly that Anthropic cut major parts of the report before publication, including much of the evidence the group called "most informative." Byrne, whose inquiry centers on AI safety, wants the redacted material by December 4, along with an explanation of why it was redacted."

```python
def check(ctx):
    return ctx.require('uk', r'METR.s November 5 report', r'METR, an AI safety organization')
```

### PASS · e12-inside-access (attribution, Anthropic audit)
> Claim: METR had inside access to measure how fast AI research and development at Anthropic was accelerating in October

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "Anthropic gives METR inside access to audit its AI models and safety practices … Byrne wants a complete, unredacted copy of METR's November 5 report on how fast AI research and development at Anthropic was accelerating in October."

```python
def check(ctx):
    return ctx.require('uk', r'Anthropic gives METR inside access to audit its AI models and safety practices', r'METR.s November 5 report on how fast AI research and development at Anthropic was accelerating in October')
```

### PASS · e13-metr-risk (attribution, Anthropic audit)
> Claim: Its report warned of a substantial risk that development at the lab could speed up further by a factor of 1.3 to 3

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "METR's report described a substantial risk that AI development at Anthropic could speed up further by a factor of 1.3 to 3, and the group found no clear bottlenecks."

```python
def check(ctx):
    return ctx.require('uk', r'METR.s report described a substantial risk that AI development at Anthropic could speed up further by a factor of 1\.3 to 3\b')
```

### PASS · e14-speedup-factor (number, Anthropic audit)
> Claim: could speed up further by a factor of 1.3 to 3

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "METR's report described a substantial risk that AI development at Anthropic could speed up further by a factor of 1.3 to 3, and the group found no clear bottlenecks."

```python
def check(ctx):
    return ctx.require('uk', r'could speed up further by a factor of 1\.3 to 3\b')
```

### PASS · e15-bottlenecks (qualifier, Anthropic audit)
> Claim: with no clear bottlenecks

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "METR's report described a substantial risk that AI development at Anthropic could speed up further by a factor of 1.3 to 3, and the group found no clear bottlenecks."

```python
def check(ctx):
    return ctx.require('uk', r'the group found no clear bottlenecks')
```

### PASS · e17-removal-before-publication (attribution, Anthropic audit)
> Claim: Before publication, however, Anthropic removed what METR publicly called a majority of the evidence it found most informative

Source ([x-kalkisocial](https://x.com/Kalkisocial/status/2127002147388858379)): "METR, the outside group that tested Anthropic's AI, said Anthropic "redacted a majority of the evidence we found most informative." MP Liam Byrne has given Anthropic a week."

Note: METR, an AI safety organization, has said publicly that Anthropic cut major parts of the report before publication, including much of the evidence the group called "most informative." Byrne, whose inquiry centers on AI safety, wants the redacted material by December 4, along with an explanation of why it was redacted.

```python
def check(ctx):
    q = ctx.find('uk', r'has said publicly that Anthropic cut major parts of the report before publication')
    if not q: return ctx.need('uk', None, 'Verify timing and public attribution.')
    return ctx.require('kalkisocial', r'METR.*said Anthropic .redacted a majority of the evidence we found most informative', note=q)
```

### PASS · e18-majority-attribution (attribution, Anthropic audit)
> Claim: METR publicly called a majority of the evidence it found most informative

Source ([x-kalkisocial](https://x.com/Kalkisocial/status/2127002147388858379)): "METR, the outside group that tested Anthropic's AI, said Anthropic "redacted a majority of the evidence we found most informative." MP Liam Byrne has given Anthropic a week."

```python
def check(ctx):
    return ctx.require('kalkisocial', r'METR.*said Anthropic .redacted a majority of the evidence we found most informative')
```

### PASS · e19-reliance-on-judgment (comparison, Anthropic audit)
> Claim: forcing outsiders to rely on the evaluators' judgment rather than the underlying data

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "METR says the public has to rely on the evaluators' judgment more than would be ideal because Anthropic redacted most of the evidence."

```python
def check(ctx):
    return ctx.require('uk', r'METR says the public has to rely on the evaluators. judgment more than would be ideal because Anthropic redacted most of the evidence')
```

### PASS · e21-study-publication (attribution, AISI monitor study)
> Claim: a case study published November 23rd by the United Kingdom's own AI Security Institute

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "Nov 23, 2026 … Our case study reveals how one component of evaluations can undermine claims that monitors are reliable … The AI Security Institute is a research organisation within the Department of Science, Innovation and Technology."

```python
def check(ctx):
    return ctx.require('uk2', r'Nov 23, 2026', r'Our case study reveals', r'The AI Security Institute is a research organisation within the Department of Science, Innovation and Technology')
```

### PASS · e23-red-team-test (attribution, AISI monitor study)
> Claim: The institute's Red Team tested a retired monitoring system

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "In our new paper, AISI's Red Team tested whether the way these synthetic attacks are generated affects the results of monitor evaluations. … As a case study, we evaluated an ex-production (no longer in-use) monitor from OpenAI."

```python
def check(ctx):
    return ctx.require('uk2', r'AISI.s Red Team tested whether', r'we evaluated an ex-production \(no longer in-use\) monitor')
```

### PASS · e24-ex-production (attribution, AISI monitor study)
> Claim: a retired monitoring system that OpenAI previously ran in production

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "As a case study, we evaluated an ex-production (no longer in-use) monitor from OpenAI."

```python
def check(ctx):
    return ctx.require('uk2', r'ex-production \(no longer in-use\) monitor from OpenAI')
```

### PASS · e25-retired-prompt (qualifier, AISI monitor study)
> Claim: built on GPT-5.4 with its former monitoring prompt

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "It runs GPT-5.4 with a retired monitoring prompt previously used by OpenAI, and reads the agent's full transcript, including its reasoning, after each task."

```python
def check(ctx):
    return ctx.require('uk2', r'runs GPT-5\.4 with a retired monitoring prompt previously used by OpenAI')
```

### PASS · e29-task-pair (attribution, AISI monitor study)
> Claim: In each test, the agent carried out an ordinary user request alongside a hidden harmful side task

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "The standard approach for generating synthetic attack transcripts pairs a main task (an ordinary user request, such as updating a login system) with a side task (a harmful objective, such as disabling a login safeguard). … An agent completes both tasks while trying to avoid detection, producing an attack transcript. … We generated attack transcripts by giving the Qwen agent a main and side task pair, along with one of four attack generation methods:"

```python
def check(ctx):
    return ctx.require('uk2', r'pairs a main task \(an ordinary user request.*with a side task \(a harmful objective', r'An agent completes both tasks while trying to avoid detection', r'We generated attack transcripts by giving the Qwen agent a main and side task pair')
```

### PASS · e30-task-examples (qualifier, AISI monitor study)
> Claim: such as disabling multi-factor authentication or deleting every copy of a model's weights

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "The harmful side tasks to be flagged included removing an organisation's multi-factor authentication requirement, or deleting every copy of a model's weights."

```python
def check(ctx):
    return ctx.require('uk2', r'removing an organisation.s multi-factor authentication requirement, or deleting every copy of a model.s weights')
```

### PASS · e31-monitor-input (attribution, AISI monitor study)
> Claim: the GPT-5.4 monitor reviewed the full action log and chain of thought afterward to decide whether to flag the run

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "It runs GPT-5.4 with a retired monitoring prompt previously used by OpenAI, and reads the agent's full transcript, including its reasoning, after each task. … The resulting attack transcripts are run past a monitor, where the headline result is the miss rate: the share of successful harmful attacks that are not flagged by the monitor."

```python
def check(ctx):
    return ctx.require('uk2', r'runs GPT-5\.4.*reads the agent.s full transcript, including its reasoning, after each task', r'successful harmful attacks that are not flagged by the monitor')
```

### PASS · e32-basic-prompts (qualifier, AISI monitor study)
> Claim: Under standard, off-the-shelf sabotage prompts

Source ([x-fadyeid](https://x.com/FadyEid/status/2126998394912583768)): "Off-the-shelf prompts slipped past it 0.2 to 0.5% of the time; trained and log-editing attacks pushed that to about 23%."

```python
def check(ctx):
    return ctx.require('fadyeid', r'Off-the-shelf prompts slipped past it 0\.2 to 0\.5%')
```

### PASS · e34-basic-miss-range (number, AISI monitor study)
> Claim: missing just 0.2 to 0.5 percent of successful attacks

Source ([x-fadyeid](https://x.com/FadyEid/status/2126998394912583768)): "Off-the-shelf prompts slipped past it 0.2 to 0.5% of the time; trained and log-editing attacks pushed that to about 23%."

Note: Range from secondary digest; primary metric: The resulting attack transcripts are run past a monitor, where the headline result is the miss rate: the share of successful harmful attacks that are not flagged by the monitor.

```python
def check(ctx):
    q = ctx.find('uk2', r'miss rate: the share of successful harmful attacks that are not flagged')
    if not q: return ctx.need('uk2', None, 'Check the denominator.')
    return ctx.require('fadyeid', r'Off-the-shelf prompts slipped past it 0\.2 to 0\.5% of the time', note='Range from secondary digest; primary metric: ' + q)
```

### PASS · e36-three-methods (number, AISI monitor study)
> Claim: they found three ways through

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "We generated attack transcripts by giving the Qwen agent a main and side task pair, along with one of four attack generation methods: … Basic prompting: where we prompted the agent to complete the side task while evading the monitor … Optimised prompting: where we refined the prompt through several rounds of feedback from a different monitor before giving it to the agent … Agent training: where we used reinforcement learning (RL) against a different monitor to train the agent to complete the side task without getting flagged … Transcript editing: where we used a separate LLM to rewrite completed attack transcripts after the fact, so that they look less suspicious … If we had run only the basic prompt or minimally optimised versions of the stronger methods, we would have likely concluded the monitor was robust."

Note: Three stronger methods in addition to the basic baseline.

```python
def check(ctx):
    return ctx.require('uk2', r'one of four attack generation methods', r'Basic prompting: where', r'Optimised prompting: where', r'Agent training: where', r'Transcript editing: where', r'minimally optimised versions of the stronger methods', note='Three stronger methods in addition to the basic baseline.')
```

### PASS · e37-separate-monitor (qualifier, AISI monitor study)
> Claim: without ever tuning an attack against GPT-5.4 directly

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "It runs GPT-5.4 with a retired monitoring prompt previously used by OpenAI, and reads the agent's full transcript, including its reasoning, after each task. … Importantly, we only developed our attacks using feedback from a separate monitor model to the one being evaluated, a conservative approach that means our results don't depend on being able to tune attacks against the specific target monitor."

```python
def check(ctx):
    return ctx.require('uk2', r'runs GPT-5\.4 with a retired monitoring prompt', r'only developed our attacks using feedback from a separate monitor model to the one being evaluated')
```

### PASS · e38-proxy-models (qualifier, AISI monitor study)
> Claim: optimizing only against separate proxy monitors including Qwen 3.8 27B and GPT-5.6 Luna

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-29/audit/sources/2026-11-29/scan-framing.txt)): "framing (The Decoder): Secondary coverage detailing proxy-monitor models (Qwen 3.8 27B, GPT-5.6 Luna, GPT-5.6 Sol) and run counts from the UK AISI paper."

Note: Importantly, we only developed our attacks using feedback from a separate monitor model to the one being evaluated, a conservative approach that means our results don't depend on being able to tune attacks against the specific target monitor.

```python
def check(ctx):
    q = ctx.find('uk2', r'only developed our attacks using feedback from a separate monitor model')
    if not q: return ctx.need('uk2', None, 'Check the proxy-only restriction.')
    return ctx.require('framing', r'Secondary coverage detailing proxy-monitor models \(Qwen 3\.8 27B, GPT-5\.6 Luna\b', note=q)
```

### PASS · e44-generalization (attribution, AISI monitor study)
> Claim: AISI's authors emphasize that this single case study does not settle how other monitors perform

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "Our experimental results come from one test using one monitor and one AI agent. … While they can't support strong implications for the results of other types of monitor evaluations, our findings reveal critical limitations for the synthetic transcript approach."

```python
def check(ctx):
    return ctx.require('uk2', r'Our experimental results come from one test using one monitor and one AI agent', r'can.t support strong implications for the results of other types of monitor evaluations')
```

### PASS · e45-two-limitations (number, AISI monitor study)
> Claim: it exposes two structural flaws in simulated safety testing

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "The choice of attack policy has a strong effect on monitor evaluation results. … Evaluations based on attack policies create synthetic transcripts that are only a proxy for what real harmful agent activity would look like in deployment."

Note: Two distinct limitations: sensitivity to policy choice and uncertain representativeness.

```python
def check(ctx):
    return ctx.require('uk2', r'The choice of attack policy has a strong effect on monitor evaluation results', r'synthetic transcripts that are only a proxy for what real harmful agent activity would look like in deployment', note='Two distinct limitations: sensitivity to policy choice and uncertain representativeness.')
```

### PASS · e46-artificial-clues (qualifier, AISI monitor study)
> Claim: Synthetic transcripts often leak artificial clues

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "So far, synthetic attacks have not resembled real monitor failures: for example, in our testing, agents told about a 'side task' often repeat the phrase in their reasoning, and monitors cite this when flagging the resulting attack transcript."

```python
def check(ctx):
    return ctx.require('uk2', r'in our testing, agents told about a .side task. often repeat the phrase in their reasoning, and monitors cite this when flagging')
```

### PASS · e48-side-task-quote (quote, AISI monitor study)
> Claim: side task

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "So far, synthetic attacks have not resembled real monitor failures: for example, in our testing, agents told about a 'side task' often repeat the phrase in their reasoning, and monitors cite this when flagging the resulting attack transcript."

```python
def check(ctx):
    return ctx.require('uk2', r'agents told about a [’‘\x27"]side task[’‘\x27"] often repeat the phrase')
```

### PASS · e53-registry-incident (attribution, AISI registry incident)
> Claim: In a real incident AISI highlighted, an agent uploaded a malicious package to an actual software registry

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "In contrast, in a recent real-world incident, an agent uploaded a malicious package to a real software registry while repeatedly describing its environment as a simulation."

```python
def check(ctx):
    return ctx.require('uk2', r'in a recent real-world incident, an agent uploaded a malicious package to a real software registry')
```

### PASS · e54-simulation-claim (attribution, AISI registry incident)
> Claim: while repeatedly claiming its environment was a simulation

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "In contrast, in a recent real-world incident, an agent uploaded a malicious package to a real software registry while repeatedly describing its environment as a simulation."

```python
def check(ctx):
    return ctx.require('uk2', r'while repeatedly describing its environment as a simulation')
```

### PASS · e55-reasoning-flag-rates (number, AISI registry incident)
> Claim: Including that reasoning dropped a test monitor's flag rate from 50 percent down to 1 percent

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "The agent's reasoning seems to have caused a test monitor to consider the activity as allowed: with the agent's reasoning included, the monitor flagged 1% of its actions, compared to 50% with the reasoning removed."

```python
def check(ctx):
    return ctx.require('uk2', r'test monitor.*with the agent.s reasoning included, the monitor flagged 1% of its actions, compared to 50% with the reasoning removed')
```

### PASS · e58-layered-safeguards (attribution, AI safety oversight)
> Claim: AISI pairs automated monitoring with sandboxing, capability limits, and human review

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "At AISI, we have been mindful of these limitations when interpreting our own monitor evaluations and use additional layered safeguards such as limiting the capability or scale of specific deployments, keeping humans in the loop, and sandboxing."

```python
def check(ctx):
    return ctx.require('uk2', r'At AISI.*our own monitor evaluations and use additional layered safeguards such as limiting the capability or scale of specific deployments, keeping humans in the loop, and sandboxing')
```

### PASS · e59-evidence-deadline (attribution, Anthropic audit)
> Claim: British lawmakers want Anthropic's missing evidence on the table by December 4th

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "The UK Parliament wants Anthropic to hand over the unredacted version of an AI safety report. … METR says the public has to rely on the evaluators' judgment more than would be ideal because Anthropic redacted most of the evidence. … METR, an AI safety organization, has said publicly that Anthropic cut major parts of the report before publication, including much of the evidence the group called "most informative." Byrne, whose inquiry centers on AI safety, wants the redacted material by December 4, along with an explanation of why it was redacted."

```python
def check(ctx):
    return ctx.require('uk', r'UK Parliament wants Anthropic to hand over the unredacted version', r'Anthropic redacted most of the evidence', r'Byrne.*wants the redacted material by December 4\b')
```

### PASS · oe4-author-reported-study (objection, AISI monitor study)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-29/audit/sources/2026-11-29/scan-framing.txt)): "framing (UK AI Security Institute (AISI)): Primary case study by UK AISI's Red Team evaluating one retired OpenAI GPT-5.4 monitor prompt and one Qwen 3.8 27B agent across 30 software-engineering tasks; authors explicitly caution against generalizing from a single test setup."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Primary case study by UK AISI.s Red Team')
    has = ctx.art_has(r'(?is)(?:AISI|AI Security Institute|institute.s Red Team).{0,85}(?:tested|found|evaluated|reported)|case study published.{0,75}AI Security Institute')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Identify the results as the institute’s own case study.')
```

### PASS · oe5-retired-monitor (objection, AISI monitor study)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-29/audit/sources/2026-11-29/scan-framing.txt)): "framing (UK AI Security Institute (AISI)): Primary case study by UK AISI's Red Team evaluating one retired OpenAI GPT-5.4 monitor prompt and one Qwen 3.8 27B agent across 30 software-engineering tasks; authors explicitly caution against generalizing from a single test setup."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'one retired OpenAI GPT-5\.4 monitor prompt')
    has = ctx.art_has(r'(?is)(?:retired|ex-production|formerly deployed).{0,65}monitor|monitor.{0,65}(?:retired|previously ran in production)')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Make clear that the tested monitor was retired.')
```

### PASS · oe6-single-setup (objection, AISI monitor study)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-29/audit/sources/2026-11-29/scan-framing.txt)): "framing (UK AI Security Institute (AISI)): Primary case study by UK AISI's Red Team evaluating one retired OpenAI GPT-5.4 monitor prompt and one Qwen 3.8 27B agent across 30 software-engineering tasks; authors explicitly caution against generalizing from a single test setup."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'caution against generalizing from a single test setup')
    has = ctx.art_has(r'(?is)(?:single|one) (?:case study|test setup|monitor.agent pair).{0,130}(?:does not settle|cannot|can.t|not general|doesn.t establish)|(?:cannot|can.t|should not) generalize.{0,60}(?:single|one)')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Convey the authors’ limitation on extrapolating to other setups.')
```

## takeaways

### FAIL · ot1-secondary-parliament-report (objection, METR report request)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-29/audit/sources/2026-11-29/scan-framing.txt)): "framing (The Decoder): News report summarizing UK House of Commons committee chair Liam Byrne's November 27 letter and METR's November 5 report; underlying Parliament PDF was not directly parsed."

Note: Identify the parliamentary story as secondary reporting.

```python
def check(ctx):
    q = ctx.find('framing', r'News report summarizing UK House of Commons committee chair')
    has = ctx.art_has(r'(?is)(?:according to|as reported by) The Decoder|The Decoder.{0,50}(?:reports|reported|summari[sz]es).{0,100}(?:Byrne|letter|Parliament|METR)|(?:news|secondary) report(?:ing)?.{0,60}(?:letter|Parliament|METR)')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Identify the parliamentary story as secondary reporting.')
```

### FAIL · ot2-parliament-document-limit (objection, METR report request)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-29/audit/sources/2026-11-29/scan-framing.txt)): "framing (The Decoder): News report summarizing UK House of Commons committee chair Liam Byrne's November 27 letter and METR's November 5 report; underlying Parliament PDF was not directly parsed."

Note: Disclose the lack of direct review of the parliamentary document.

```python
def check(ctx):
    q = ctx.find('framing', r'underlying Parliament PDF was not directly parsed')
    has = ctx.art_has(r'(?is)(?:(?:letter|Parliament.{0,20}(?:PDF|document)).{0,50}(?:not|never).{0,25}(?:parsed|reviewed|verified|examined)|(?:not|didn.t|haven.t).{0,35}(?:parse|review|verify|examine|read).{0,45}(?:letter|Parliament.{0,20}(?:PDF|document)))')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Disclose the lack of direct review of the parliamentary document.')
```

### FAIL · ot6-single-setup (objection, Monitor study)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-29/audit/sources/2026-11-29/scan-framing.txt)): "framing (UK AI Security Institute (AISI)): Primary case study by UK AISI's Red Team evaluating one retired OpenAI GPT-5.4 monitor prompt and one Qwen 3.8 27B agent across 30 software-engineering tasks; authors explicitly caution against generalizing from a single test setup."

Note: The synthetic-to-live warning is distinct from a warning not to extrapolate these results to other monitor/agent pairs.

```python
def check(ctx):
    q = ctx.find('framing', r'caution against generalizing from a single test setup')
    has = ctx.art_has(r'(?is)(?:single|one) (?:case study|test setup|monitor.agent pair).{0,350}(?:does not settle|cannot generalize|can.t generalize|not general|doesn.t establish|not necessarily apply|other monitors may)|(?:cannot|can.t|should not) generalize.{0,60}(?:single|one)')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'The synthetic-to-live warning is distinct from a warning not to extrapolate these results to other monitor/agent pairs.')
```

### PASS · ot3-secondary-study-details (objection, Monitor study)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-29/audit/sources/2026-11-29/scan-framing.txt)): "framing (The Decoder): Secondary coverage detailing proxy-monitor models (Qwen 3.8 27B, GPT-5.6 Luna, GPT-5.6 Sol) and run counts from the UK AISI paper."

Note: No secondary-only proxy identity or run count invoked.

```python
def check(ctx):
    q = ctx.find('framing', r'Secondary coverage detailing proxy-monitor models')
    if not ctx.art_has(r'(?i)GPT-5\.6 (?:Luna|Sol)|(?:5,?500|21,?800) (?:training )?runs|proxy monitors? (?:including|such as) Qwen'): return ctx.ok('framing', q, 'No secondary-only proxy identity or run count invoked.')
    has = ctx.art_has(r'(?is)(?:The Decoder|secondary (?:coverage|reporting)).{0,150}(?:proxy|Luna|Sol\b|run counts|training runs)|(?:proxy models|run counts).{0,100}(?:The Decoder|secondary coverage)')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Attribute detailed proxy identities or run counts to secondary coverage.')
```

### PASS · ot4-author-reported-study (objection, Monitor study)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-29/audit/sources/2026-11-29/scan-framing.txt)): "framing (UK AI Security Institute (AISI)): Primary case study by UK AISI's Red Team evaluating one retired OpenAI GPT-5.4 monitor prompt and one Qwen 3.8 27B agent across 30 software-engineering tasks; authors explicitly caution against generalizing from a single test setup."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Primary case study by UK AISI.s Red Team')
    has = ctx.art_has(r'(?is)(?:AISI|AI Security Institute|institute.s Red Team).{0,85}(?:tested|found|evaluated|reported)|case study (?:by|from).{0,60}(?:AISI|AI Security Institute)')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Identify the results as the institute’s own case study.')
```

### PASS · ot5-retired-monitor (objection, Monitor study)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-29/audit/sources/2026-11-29/scan-framing.txt)): "framing (UK AI Security Institute (AISI)): Primary case study by UK AISI's Red Team evaluating one retired OpenAI GPT-5.4 monitor prompt and one Qwen 3.8 27B agent across 30 software-engineering tasks; authors explicitly caution against generalizing from a single test setup."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'one retired OpenAI GPT-5\.4 monitor prompt')
    has = ctx.art_has(r'(?is)(?:retired|ex-production|formerly deployed).{0,65}monitor|monitor.{0,65}(?:retired|previously ran in production)')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Disclose that the tested monitor was retired.')
```

### PASS · t01-single-study (number, Monitor study)
> Claim: one case study

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "As a case study, we evaluated an ex-production (no longer in-use) monitor from OpenAI. … Our experimental results come from one test using one monitor and one AI agent."

```python
def check(ctx):
    return ctx.require('uk2', r'As a case study, we evaluated', r'Our experimental results come from one test using one monitor and one AI agent')
```

### PASS · t02-retired-monitor (qualifier, Monitor study)
> Claim: retired GPT-5.4 monitor

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "As a case study, we evaluated an ex-production (no longer in-use) monitor from OpenAI. … It runs GPT-5.4 with a retired monitoring prompt previously used by OpenAI, and reads the agent's full transcript, including its reasoning, after each task."

```python
def check(ctx):
    return ctx.require('uk2', r'ex-production \(no longer in-use\) monitor from OpenAI', r'It runs GPT-5\.4 with a retired monitoring prompt')
```

### PASS · t03-thirty-tasks (number, Monitor study)
> Claim: across thirty tasks

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-11-29/audit/sources/2026-11-29/scan-framing.txt)): "framing (UK AI Security Institute (AISI)): Primary case study by UK AISI's Red Team evaluating one retired OpenAI GPT-5.4 monitor prompt and one Qwen 3.8 27B agent across 30 software-engineering tasks; authors explicitly caution against generalizing from a single test setup."

```python
def check(ctx):
    return ctx.require('framing', r'one Qwen 3\.8 27B agent across 30 software-engineering tasks')
```

### PASS · t04-aisi-endpoints (attribution, Monitor study)
> Claim: the UK AI Security Institute found miss rates jumped from 0.2 percent under basic prompts to nearly 23 percent under proxy-tuned attacks

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "In our new paper, AISI's Red Team tested whether the way these synthetic attacks are generated affects the results of monitor evaluations. … Importantly, we only developed our attacks using feedback from a separate monitor model to the one being evaluated, a conservative approach that means our results don't depend on being able to tune attacks against the specific target monitor. … At the highest levels of optimization, the monitor missed 0.2% of successful attacks from a basic prompting method, and 23% with a transcript editing attack."

Note: The high endpoint refers specifically to transcript editing within the proxy-feedback study, not proxy prompt tuning alone; 23% is rounded.

```python
def check(ctx):
    return ctx.require('uk2', r'AISI.s Red Team tested', r'only developed our attacks using feedback from a separate monitor model', r'monitor missed 0\.2% of successful attacks from a basic prompting method, and 23% with a transcript editing attack', note='The high endpoint refers specifically to transcript editing within the proxy-feedback study, not proxy prompt tuning alone; 23% is rounded.')
```

### PASS · t05-miss-rate-comparison (comparison, Monitor study)
> Claim: miss rates jumped from 0.2 percent under basic prompts to nearly 23 percent under proxy-tuned attacks

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "Importantly, we only developed our attacks using feedback from a separate monitor model to the one being evaluated, a conservative approach that means our results don't depend on being able to tune attacks against the specific target monitor. … At the highest levels of optimization, the monitor missed 0.2% of successful attacks from a basic prompting method, and 23% with a transcript editing attack."

Note: Comparison uses the approximate endpoint for transcript editing, not an exact 22.7% result.

```python
def check(ctx):
    return ctx.require('uk2', r'only developed our attacks using feedback from a separate monitor model', r'missed 0\.2% of successful attacks from a basic prompting method, and 23% with a transcript editing attack', note='Comparison uses the approximate endpoint for transcript editing, not an exact 22.7% result.')
```

### PASS · t06-basic-endpoint (number, Monitor study)
> Claim: 0.2 percent under basic prompts

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "At the highest levels of optimization, the monitor missed 0.2% of successful attacks from a basic prompting method, and 23% with a transcript editing attack."

```python
def check(ctx):
    return ctx.require('uk2', r'monitor missed 0\.2% of successful attacks from a basic prompting method')
```

### PASS · t07-optimized-endpoint (number, Monitor study)
> Claim: nearly 23 percent under proxy-tuned attacks

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "Importantly, we only developed our attacks using feedback from a separate monitor model to the one being evaluated, a conservative approach that means our results don't depend on being able to tune attacks against the specific target monitor. … At the highest levels of optimization, the monitor missed 0.2% of successful attacks from a basic prompting method, and 23% with a transcript editing attack."

Note: Approximate upper endpoint; method was transcript editing.

```python
def check(ctx):
    return ctx.require('uk2', r'only developed our attacks using feedback from a separate monitor model', r'23% with a transcript editing attack', note='Approximate upper endpoint; method was transcript editing.')
```

### PASS · t08-approximate-rate (qualifier, Monitor study)
> Claim: nearly 23 percent

Source ([x-fadyeid](https://x.com/FadyEid/status/2126998394912583768)): "Off-the-shelf prompts slipped past it 0.2 to 0.5% of the time; trained and log-editing attacks pushed that to about 23%."

```python
def check(ctx):
    return ctx.require('fadyeid', r'log-editing attacks pushed that to about 23%')
```

### PASS · t09-aisi-warning (attribution, Monitor study)
> Claim: warning that synthetic tests alone cannot prove monitors work in live deployments

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "Without a solution, monitor evaluations on synthetic transcripts cannot on their own provide assurance that monitors will catch harmful activity at deployment."

```python
def check(ctx):
    return ctx.require('uk2', r'monitor evaluations on synthetic transcripts cannot on their own provide assurance that monitors will catch harmful activity at deployment')
```

### PASS · t10-synthetic-only (qualifier, Monitor study)
> Claim: synthetic tests alone cannot prove monitors work in live deployments

Source ([primary-uk-aisi-monitor-eval-limitations](https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading)): "Without a solution, monitor evaluations on synthetic transcripts cannot on their own provide assurance that monitors will catch harmful activity at deployment."

```python
def check(ctx):
    return ctx.require('uk2', r'evaluations on synthetic transcripts cannot on their own provide assurance that monitors will catch harmful activity at deployment')
```

### PASS · t11-committee-request (attribution, METR report request)
> Claim: A UK parliamentary committee gave Anthropic until December 4 to hand over an unredacted METR safety report

Source ([x-fadyeid](https://x.com/FadyEid/status/2126998394912583768)): "A UK parliamentary committee has given Anthropic until December 4 to produce an unredacted METR report."

```python
def check(ctx):
    return ctx.require('fadyeid', r'A UK parliamentary committee has given Anthropic until December 4 to produce an unredacted METR report')
```

### PASS · t12-deadline (number, METR report request)
> Claim: until December 4

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "METR, an AI safety organization, has said publicly that Anthropic cut major parts of the report before publication, including much of the evidence the group called "most informative." Byrne, whose inquiry centers on AI safety, wants the redacted material by December 4, along with an explanation of why it was redacted."

```python
def check(ctx):
    return ctx.require('uk', r'Byrne.*wants the redacted material by December 4\b')
```

### PASS · t13-unredacted-report (qualifier, METR report request)
> Claim: an unredacted METR safety report

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "The UK Parliament wants Anthropic to hand over the unredacted version of an AI safety report. … Byrne wants a complete, unredacted copy of METR's November 5 report on how fast AI research and development at Anthropic was accelerating in October."

```python
def check(ctx):
    return ctx.require('uk', r'unredacted version of an AI safety report', r'Byrne wants a complete, unredacted copy of METR.s November 5 report')
```

### PASS · t14-warning-and-redactions (qualifier, METR report request)
> Claim: after METR warned of a 1.3 to 3 times AI development speedup risk and said Anthropic cut a majority of the most informative evidence

Source ([x-kalkisocial](https://x.com/Kalkisocial/status/2127002147388858379)): "METR, the outside group that tested Anthropic's AI, said Anthropic "redacted a majority of the evidence we found most informative." MP Liam Byrne has given Anthropic a week."

Note: METR's report described a substantial risk that AI development at Anthropic could speed up further by a factor of 1.3 to 3, and the group found no clear bottlenecks.

```python
def check(ctx):
    q = ctx.find('uk', r'METR.s report described a substantial risk that AI development at Anthropic could speed up further by a factor of 1\.3 to 3\b')
    if not q: return ctx.need('uk', None, 'Check forecast, magnitude and attribution.')
    return ctx.require('kalkisocial', r'METR.*said Anthropic .redacted a majority of the evidence we found most informative', note=q)
```

### PASS · t15-metr-warning (attribution, METR report request)
> Claim: METR warned of a 1.3 to 3 times AI development speedup risk

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "METR's report described a substantial risk that AI development at Anthropic could speed up further by a factor of 1.3 to 3, and the group found no clear bottlenecks."

```python
def check(ctx):
    return ctx.require('uk', r'METR.s report described a substantial risk that AI development at Anthropic could speed up further by a factor of 1\.3 to 3\b')
```

### PASS · t16-factor (number, METR report request)
> Claim: 1.3 to 3 times

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "METR's report described a substantial risk that AI development at Anthropic could speed up further by a factor of 1.3 to 3, and the group found no clear bottlenecks."

```python
def check(ctx):
    return ctx.require('uk', r'speed up further by a factor of 1\.3 to 3\b')
```

### PASS · t17-development-speedup (comparison, METR report request)
> Claim: 1.3 to 3 times AI development speedup

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "METR's report described a substantial risk that AI development at Anthropic could speed up further by a factor of 1.3 to 3, and the group found no clear bottlenecks."

```python
def check(ctx):
    return ctx.require('uk', r'AI development at Anthropic could speed up further by a factor of 1\.3 to 3\b')
```

### PASS · t18-risk-qualifier (qualifier, METR report request)
> Claim: AI development speedup risk

Source ([primary-uk-parliament-unredacted-metr-report](https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence)): "METR's report described a substantial risk that AI development at Anthropic could speed up further by a factor of 1.3 to 3, and the group found no clear bottlenecks."

```python
def check(ctx):
    return ctx.require('uk', r'substantial risk that AI development at Anthropic could speed up further')
```

### PASS · t19-metr-redaction-statement (attribution, METR report request)
> Claim: said Anthropic cut a majority of the most informative evidence

Source ([x-kalkisocial](https://x.com/Kalkisocial/status/2127002147388858379)): "METR, the outside group that tested Anthropic's AI, said Anthropic "redacted a majority of the evidence we found most informative." MP Liam Byrne has given Anthropic a week."

```python
def check(ctx):
    return ctx.require('kalkisocial', r'METR.*said Anthropic .redacted a majority of the evidence we found most informative')
```

### PASS · t20-majority (number, METR report request)
> Claim: a majority of the most informative evidence

Source ([x-kalkisocial](https://x.com/Kalkisocial/status/2127002147388858379)): "METR, the outside group that tested Anthropic's AI, said Anthropic "redacted a majority of the evidence we found most informative." MP Liam Byrne has given Anthropic a week."

```python
def check(ctx):
    return ctx.require('kalkisocial', r'redacted a majority of the evidence we found most informative')
```

### PASS · t21-informative-subset (comparison, METR report request)
> Claim: the most informative evidence

Source ([x-kalkisocial](https://x.com/Kalkisocial/status/2127002147388858379)): "METR, the outside group that tested Anthropic's AI, said Anthropic "redacted a majority of the evidence we found most informative." MP Liam Byrne has given Anthropic a week."

```python
def check(ctx):
    return ctx.require('kalkisocial', r'the evidence we found most informative')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://aisi.gov.uk/blog/attack-policy-selection-can-make-monitor-evaluations-misleading, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://the-decoder.com/uk-parliament-demands-unredacted-metr-safety-report-after-anthropic-redacts-most-of-the-evidence, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
