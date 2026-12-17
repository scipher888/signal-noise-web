# Executable audit, Daily State of AI 2026-12-17

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 80 | 17 | 31 | 0 |
| takeaways | 20 | 0 | 1 | 0 |

## Sources
- `primary-gemini-titanium-cyber-defense`: [Advancing frontier cyber defense with Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) (sha256 fc9d671dd960…)
- `x-googledeepmind`: [X post by @GoogleDeepMind (Google DeepMind)](https://x.com/GoogleDeepMind/status/2133231054593167371) (sha256 d4c6238c1b14…)
- `x-demishassabis`: [X post by @demishassabis (Demis Hassabis)](https://x.com/demishassabis/status/2133243450736730354) (sha256 6d68b024fdd4…)
- `x-wallstengine`: [X post by @wallstengine (Wall St Engine)](https://x.com/wallstengine/status/2133233145646551491) (sha256 264d5d250b91…)
- `primary-four-states-lawsuit-high-risk-ai`: [Four states sued AI companies, citing 'reckless' agentic hacking spree](https://cyberscoop.com/four-states-sue-openai-anthropic-google-deepseek-ai-hacking-safeguards/) (sha256 0b934c50eca4…)
- `x-polymarket`: [X post by @Polymarket (Polymarket)](https://x.com/Polymarket/status/2133188557766275484) (sha256 3eeeba468d5f…)
- `x-cnnbrk`: [X post by @cnnbrk (CNN Breaking News)](https://x.com/cnnbrk/status/2133197518829707776) (sha256 4b220b6496ca…)
- `x-swangentr`: [X post by @swangentr (Steven Wang)](https://x.com/swangentr/status/2133270363689963544) (sha256 d3c1c91b26c1…)
- `x-dummerspast39`: [X post by @dummerspast39 (Binkg)](https://x.com/dummerspast39/status/2133213706674712704) (sha256 d6b332cac65e…)
- `x-krishnanrohit`: [X post by @krishnanrohit (rohit)](https://x.com/krishnanrohit/status/2133348520543551777) (sha256 919ee91f28b2…)
- `primary-trace-act-open-weights-petition`: [Protect Open Models. Protect Free Speech. Protect American Innovation.](https://openintelligence.foundation/protect-open-models/) (sha256 ffc76cb2e504…)
- `x-jeffdean`: [X post by @JeffDean (Jeff Dean)](https://x.com/JeffDean/status/2133181605690683397) (sha256 3d816ea312b4…)
- `x-ns123abc`: [X post by @ns123abc (NIK)](https://x.com/ns123abc/status/2133235678435484051) (sha256 7e251b547a5d…)
- `x-nostrface`: [X post by @nostrface (NostrFace)](https://x.com/nostrface/status/2133263576781750509) (sha256 0d5d54f8b0bc…)
- `x-ramez`: [X post by @ramez (Ramez Naam)](https://x.com/ramez/status/2133233885286908411) (sha256 181cb9862dbe…)
- `primary-deepseek-v41-flash-1214-coding-benchmark`: [DeepSeek V4.1 Flash 1214 coding benchmark: tied #4 of 36](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark) (sha256 03f430371587…)
- `x-requestyai`: [X post by @RequestyAI (Requesty)](https://x.com/RequestyAI/status/2133186856107856091) (sha256 317fd50015e3…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt) (sha256 92f85e37b44b…)
- `primary-four-states-lawsuit-high-risk-ai-pbs`: [4 states sue AI companies for more safety measures before 'high-risk' technology is released](https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released) (sha256 c88c70c501c9…)

## episode

### FAIL · e05-researchers (number, TRACE Act)
> Claim: over seventeen hundred researchers opposing the TRACE Act's identity checks

Source ([primary-trace-act-open-weights-petition](https://openintelligence.foundation/protect-open-models/)): "We, the undersigned citizens, researchers, engineers, educators, entrepreneurs, students, and organizations, call upon Congress to protect open source and open-weight artificial intelligence, defend constitutional freedoms, and preserve America's competitive and innovative AI ecosystem."

Note: The petition has mixed signatory categories; the reported tally does not verify a researcher-only count.

```python
def check(ctx):
    q = ctx.find('trace', r'undersigned citizens, researchers, engineers, educators, entrepreneurs, students, and organizations')
    return ctx.fail('trace', q, 'The petition has mixed signatory categories; the reported tally does not verify a researcher-only count.') if q else ctx.need('trace', None, 'Verify the number of researchers separately.')
```

### FAIL · e104-id-download (qualifier, TRACE Act)
> Claim: Forcing platforms to collect names, phone numbers, and government ID to download model weights over a command line or API

Source ([x-ns123abc](https://x.com/ns123abc/status/2133235678435484051)): "Your name, affiliation, verified email, phone number & IP logging would be required even over CLI and API (plus government ID to upload)."

Note: The cited summary attaches government ID to uploads, not downloads.

```python
def check(ctx):
    q = ctx.find('ns123abc', r'Your name, affiliation, verified email, phone number & IP logging.*even over CLI and API \(plus government ID to upload\)')
    return ctx.fail('ns123abc', q, 'The cited summary attaches government ID to uploads, not downloads.') if q else ctx.need('ns123abc', None, 'Verify separate upload and download requirements.')
```

### FAIL · e15-joint-attribution (attribution, Gemini Titanium)
> Claim: Demis Hassabis and scientist Raluca Ada Popa say automated attacks require specialized defensive models across seven tasks

Source ([x-demishassabis](https://x.com/demishassabis/status/2133243450736730354)): "Gemini Titanium brings frontier cyber defence to approved partners via our Fairwind Beacon program - helping safeguard vital systems and stay ahead of rapidly evolving threats."

Note: The supplied Hassabis statement does not make the seven-task argument attributed to both speakers.

```python
def check(ctx):
    q = ctx.find('demishassabis', r'Gemini Titanium brings frontier cyber defence to approved partners')
    return ctx.fail('demishassabis', q, 'The supplied Hassabis statement does not make the seven-task argument attributed to both speakers.') if q else ctx.need('demishassabis', None, 'Check the joint attribution.')
```

### FAIL · e18-scores (attribution, Gemini Titanium)
> Claim: Google reports Titanium scored ninety-two point two percent pass at one on SEC-bench Pro, ninety-nine point two percent on SRE-Bench, and zero point three percent attack success on Gray Swan's Indirect Prompt Injection Benchmark two point zero

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "On Gray Swan's newly released Indirect Prompt Injection Benchmark 2.0 - an expanded, harder evaluation - Titanium achieves a state-of-the-art 0.3% attack success rate at 15 attempts (ASR@15, lower is better)."

Note: The injection result is specifically ASR at 15 attempts, not an unqualified attack success rate.

```python
def check(ctx):
    q = ctx.find('gemini', r'Indirect Prompt Injection Benchmark 2\.0.*0\.3% attack success rate at 15 attempts')
    return ctx.fail('gemini', q, 'The injection result is specifically ASR at 15 attempts, not an unqualified attack success rate.') if q else ctx.need('gemini', None, 'Verify all three scores and their metrics.')
```

### FAIL · e21-injection-score (number, Gemini Titanium)
> Claim: zero point three percent attack success on Gray Swan's Indirect Prompt Injection Benchmark two point zero

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "On Gray Swan's newly released Indirect Prompt Injection Benchmark 2.0 - an expanded, harder evaluation - Titanium achieves a state-of-the-art 0.3% attack success rate at 15 attempts (ASR@15, lower is better)."

Note: Missing the 15-attempt qualifier.

```python
def check(ctx):
    q = ctx.find('gemini', r'Gray Swan[’\x27]s newly released Indirect Prompt Injection Benchmark 2\.0.*0\.3% attack success rate at 15 attempts')
    if q and ctx.art_has(r'at (?:15|fifteen) attempts|ASR@15'):
        return ctx.ok('gemini', q)
    return ctx.fail('gemini', q, 'Missing the 15-attempt qualifier.') if q else ctx.need('gemini', None, 'Verify the score and attempt budget.')
```

### FAIL · e25-zero-days (number, Gemini Titanium)
> Claim: five researchers uncovered over one hundred zero-days in forty-eight hours

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "Through an early testing program, we shared Titanium for 48 hours with five leading cyber researchers and research groups to collect feedback."

Note: Five counts researchers and research groups, not five individual researchers.

```python
def check(ctx):
    q = ctx.find('gemini', r'shared Titanium for 48 hours with five leading cyber researchers and research groups')
    return ctx.fail('gemini', q, 'Five counts researchers and research groups, not five individual researchers.') if q else ctx.need('gemini', None, 'Verify participants, window and discovery count.')
```

### FAIL · e27-wiz (number, Gemini Titanium)
> Claim: Wiz's Red Agent bypassed cloud controls in fifteen minutes after three hundred seventy agent-hours failed

Source ([x-wallstengine](https://x.com/wallstengine/status/2133233145646551491)): "• Gained unauthorized cloud access in an approved security test in just 15 minutes, after other AI agents spent over 370 hours without finding a single critical flaw."

Note: The prior effort was over 370 hours and yielded no critical finding; the claim drops both qualifications.

```python
def check(ctx):
    q = ctx.find('wallstengine', r'approved security test in just 15 minutes, after other AI agents spent over 370 hours without finding a single critical flaw')
    return ctx.fail('wallstengine', q, 'The prior effort was over 370 hours and yielded no critical finding; the claim drops both qualifications.') if q else ctx.need('wallstengine', None, 'Verify timing and the prior-run outcome.')
```

### FAIL · e46-compute (number, Four-state lawsuit)
> Claim: mandate ten percent of compute for safety

Source ([primary-four-states-lawsuit-high-risk-ai-pbs](https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released)): "AI companies should also be forced to make sure their systems are secure so that their models can't duplicated by rivals or escape "training environments." They should also be banned from using confidentiality agreements to muzzle whistleblowers and required to use at least 10% of their computing power for safety research, the filing says."

Note: The proposal specifies a minimum, not a fixed allocation.

```python
def check(ctx):
    q = ctx.find('four2', r'at least 10% of their computing power for safety research')
    return ctx.fail('four2', q, 'The proposal specifies a minimum, not a fixed allocation.') if q else ctx.need('four2', None, 'Verify the compute threshold.')
```

### FAIL · e49-release-warnings (attribution, Four-state lawsuit)
> Claim: X summaries of whistleblower filings allege OpenAI shipped GPT-5.6 Sol and GPT-6 Astra despite misalignment warnings

Source ([x-dummerspast39](https://x.com/dummerspast39/status/2133213706674712704)): "> Before GPT-6 Astra launched they were losing the ability to even read the model's thoughts"

Note: The Astra warning described is about loss of interpretability; the explicit misalignment evidence concerns Sol.

```python
def check(ctx):
    q = ctx.find('dummerspast39', r'Before GPT-6 Astra launched they were losing the ability to even read the model.s thoughts')
    return ctx.fail('dummerspast39', q, 'The Astra warning described is about loss of interpretability; the explicit misalignment evidence concerns Sol.') if q else ctx.need('dummerspast39', None, 'Verify the warning for each model.')
```

### FAIL · e50-misalignment (qualifier, Four-state lawsuit)
> Claim: despite misalignment warnings

Source ([x-dummerspast39](https://x.com/dummerspast39/status/2133213706674712704)): "> Before GPT-6 Astra launched they were losing the ability to even read the model's thoughts"

Note: The shared qualifier overstates the evidence for Astra.

```python
def check(ctx):
    q = ctx.find('dummerspast39', r'Before GPT-6 Astra launched they were losing the ability to even read the model.s thoughts')
    return ctx.fail('dummerspast39', q, 'The shared qualifier overstates the evidence for Astra.') if q else ctx.need('dummerspast39', None, 'Verify which releases had misalignment warnings.')
```

### FAIL · e55-sandboxes (attribution, Four-state lawsuit)
> Claim: labs cite added sandboxes since summer

Source ([primary-four-states-lawsuit-high-risk-ai](https://cyberscoop.com/four-states-sue-openai-anthropic-google-deepseek-ai-hacking-safeguards/)): "Since the summer hacks, frontier companies have worked to build basic cybersecurity sandbox controls and monitoring around their test models.Many executives, however, still publicly say they cannot predict or control the outputs of their own technology."

Note: Reporting on work to build controls does not establish completed additions or that labs themselves cited them.

```python
def check(ctx):
    q = ctx.find('four', r'Since the summer hacks, frontier companies have worked to build basic cybersecurity sandbox controls and monitoring')
    return ctx.fail('four', q, 'Reporting on work to build controls does not establish completed additions or that labs themselves cited them.') if q else ctx.need('four', None, 'Verify lab statements and implementation status.')
```

### FAIL · e68-vital (attribution, TRACE Act)
> Claim: Dean called open models vital to the ecosystem

Source ([x-jeffdean](https://x.com/JeffDean/status/2133181605690683397)): "I believe strongly that open models are an important piece of the AI ecosystem. https://t.co/flHuVjM9Jm"

Note: Important does not establish indispensable or vital.

```python
def check(ctx):
    q = ctx.find('jeffdean', r'open models are an important piece of the AI ecosystem')
    return ctx.fail('jeffdean', q, 'Important does not establish indispensable or vital.') if q else ctx.need('jeffdean', None, 'Verify Dean’s characterization.')
```

### FAIL · e69-precedents (attribution, TRACE Act)
> Claim: the petition cites First Amendment precedents protecting code and scientific publications

Source ([primary-trace-act-open-weights-petition](https://openintelligence.foundation/protect-open-models/)): "Lamont v. Postmaster General (1965): The Supreme Court struck down a government-imposed administrative requirement for receiving foreign political publications"

Note: The publication precedent cited concerns foreign political publications; scientific publications are used as an analogy.

```python
def check(ctx):
    q = ctx.find('trace', r'Lamont.*struck down.*requirement for receiving foreign political publications')
    return ctx.fail('trace', q, 'The publication precedent cited concerns foreign political publications; scientific publications are used as an analogy.') if q else ctx.need('trace', None, 'Verify the subject of the publication precedent.')
```

### FAIL · e72-distribution (attribution, TRACE Act)
> Claim: decentralized advocates say weights will move over Nostr and BitTorrent

Source ([x-nostrface](https://x.com/nostrface/status/2133263576781750509)): "pick a model. pull over nostr + bittorrent. done."

Note: One advocate recommends these channels; the post does not establish a prediction by multiple advocates.

```python
def check(ctx):
    q = ctx.find('nostrface', r'pull over nostr \+ bittorrent')
    return ctx.fail('nostrface', q, 'One advocate recommends these channels; the post does not establish a prediction by multiple advocates.') if q else ctx.need('nostrface', None, 'Verify speakers and whether they predict or recommend distribution.')
```

### FAIL · e74-cyberscoop-date (attribution, TRACE Act)
> Claim: CyberScoop today notes Chinese open-weight models including DeepSeek, Qwen, and GLM have powered global AI cyberattacks

Source ([primary-four-states-lawsuit-high-risk-ai](https://cyberscoop.com/four-states-sue-openai-anthropic-google-deepseek-ai-hacking-safeguards/)): "December 16, 2026"

Note: CyberScoop reports the substance, but dated the article December 16, not the episode’s stated December 17.

```python
def check(ctx):
    q = ctx.find('four', r'Chinese open-source models like GLM, DeepSeek and Qwen have been used in many of the AI-powered attacks currently sweeping the globe')
    d = ctx.find('four', r'December 16, 2026')
    return ctx.fail('four', d, 'CyberScoop reports the substance, but dated the article December 16, not the episode’s stated December 17.') if q and d else ctx.need('four', q, 'Verify substance and publication date.')
```

### FAIL · e86-test-commands (comparison, Requesty benchmark)
> Claim: 1214 ran forty-three percent more test commands in fewer turns

Source ([primary-deepseek-v41-flash-1214-coding-benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)): "Per task, 1214 runs 43% more commands (builds, tests, greps) and reads 33% fewer files."

Note: The 43% covers all commands, not the test-command subset. The fewer-turn comparison also has a shared-solved-task qualifier.

```python
def check(ctx):
    q = ctx.find('deepseek', r'1214 runs 43% more commands \(builds, tests, greps\)')
    return ctx.fail('deepseek', q, 'The 43% covers all commands, not the test-command subset. The fewer-turn comparison also has a shared-solved-task qualifier.') if q else ctx.need('deepseek', None, 'Verify command category and median-turn population.')
```

### FAIL · oe8-legal-perspective (objection, TRACE Act)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "11301's provisions and First Amendment arguments from the signatories' perspective rather than an independent legal ruling."

Note: Present the legal interpretation as the signatories’ argument, not a ruling.

```python
def check(ctx):
    q = ctx.find('framing', r'from the signatories.s? perspective rather than an independent legal ruling')
    return ctx.ok('framing', q) if ctx.art_has(r'not (?:an? )?(?:independent )?(?:legal|court) ruling|(?:petition|signatories|letter) (?:argues?|contends?|interprets?|characterizes?)[^.!?]{0,160}(?:bill|First Amendment|constitutional)') else ctx.fail('framing', q, 'Present the legal interpretation as the signatories’ argument, not a ruling.')
```

### NEEDS-HUMAN · e01-date (number, Daily State of AI)
> Claim: Thursday, December 17th, 2026

Source ([primary-four-states-lawsuit-high-risk-ai-pbs](https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released)): "Four states filed a lawsuit on Wednesday accusing artificial intelligence companies of knowingly working on dangerous "high-risk AI" and urging a court to require them to take additional safety measures before releasing new AI models."

Note: The preceding Wednesday is consistent with the date, but the source does not establish the episode date.

```python
def check(ctx):
    return ctx.need('four2', ctx.find('four2', r'on Wednesday') , 'The preceding Wednesday is consistent with the date, but the source does not establish the episode date.')
```

### NEEDS-HUMAN · e02-count (number, Daily State of AI)
> Claim: Today's feeds center on four debates

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "STORY: Google DeepMind launches Gemini Titanium frontier cybersecurity model with gated Fairwind Beacon access"

Note: The scan selects stories; it does not establish what the wider feeds center on.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'^STORY:'), 'The scan selects stories; it does not establish what the wider feeds center on.')
```

### NEEDS-HUMAN · e100-self-review-opinion (opinion, Four-state lawsuit)
> Claim: companies grading their own homework invites justified skepticism

Note: Opinion about credibility.

```python
def check(ctx):
    return ctx.need(None, None, 'Opinion about credibility.')
```

### NEEDS-HUMAN · e101-industrial-policy (opinion, Four-state lawsuit)
> Claim: asking a federal judge to freeze frontier training until state monitors approve and to dictate fixed compute percentages is clumsy industrial policy

Source ([primary-four-states-lawsuit-high-risk-ai-pbs](https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released)): "AI companies should also be forced to make sure their systems are secure so that their models can't duplicated by rivals or escape "training environments." They should also be banned from using confidentiality agreements to muzzle whistleblowers and required to use at least 10% of their computing power for safety research, the filing says."

Note: Policy opinion; its factual premise should distinguish a minimum from a fixed allocation.

```python
def check(ctx):
    return ctx.need('four2', ctx.find('four2', r'at least 10% of their computing power for safety research'), 'Policy opinion; its factual premise should distinguish a minimum from a fixed allocation.')
```

### NEEDS-HUMAN · e102-injunction-effects (comparison, Four-state lawsuit)
> Claim: Court injunctions slow accountable domestic teams far more effectively than they restrain determined rivals or unmonitored actors abroad

Note: Requires comparative enforcement and outcome evidence.

```python
def check(ctx):
    return ctx.need(None, None, 'Requires comparative enforcement and outcome evidence.')
```

### NEEDS-HUMAN · e103-coalition-opinion (opinion, TRACE Act)
> Claim: the open-models coalition wins cleanly

Note: Judgment about the debate.

```python
def check(ctx):
    return ctx.need(None, None, 'Judgment about the debate.')
```

### NEEDS-HUMAN · e105-software-opinion (opinion, TRACE Act)
> Claim: Forcing platforms to collect names, phone numbers, and government ID to download model weights over a command line or API misunderstands how software moves

Source ([x-ns123abc](https://x.com/ns123abc/status/2133235678435484051)): "Your name, affiliation, verified email, phone number & IP logging would be required even over CLI and API (plus government ID to upload)."

Note: The conclusion is opinion; the factual premise conflates upload and download requirements in the cited summary.

```python
def check(ctx):
    return ctx.need('ns123abc', ctx.find('ns123abc', r'plus government ID to upload'), 'The conclusion is opinion; the factual premise conflates upload and download requirements in the cited summary.')
```

### NEEDS-HUMAN · e106-export-history (comparison, TRACE Act)
> Claim: nineteen-nineties encryption export controls broke down once source code could be printed or mirrored anywhere

Source ([primary-trace-act-open-weights-petition](https://openintelligence.foundation/protect-open-models/)): "Bernstein v. U.S. Department of State (1996) and Junger v. Daley (2000): Federal courts recognized computer source code as protected expression"

Note: The precedent does not establish the proposed historical cause of the controls’ breakdown.

```python
def check(ctx):
    return ctx.need('trace', ctx.find('trace', r'Bernstein v\. U\.S\. Department of State.*computer source code as protected expression'), 'The precedent does not establish the proposed historical cause of the controls’ breakdown.')
```

### NEEDS-HUMAN · e107-distribution-opinion (opinion, TRACE Act)
> Claim: centralized download gates only push open weights onto peer-to-peer networks while chilling legitimate research and startups

Note: Predictive policy judgment; the exclusive causal claim requires evidence.

```python
def check(ctx):
    return ctx.need(None, None, 'Predictive policy judgment; the exclusive causal claim requires evidence.')
```

### NEEDS-HUMAN · e108-legislative-opinion (opinion, TRACE Act)
> Claim: Lawmakers should police actual cyberattacks and harden targets rather than putting tollbooths on public math

Note: Policy recommendation.

```python
def check(ctx):
    return ctx.need(None, None, 'Policy recommendation.')
```

### NEEDS-HUMAN · e109-price-opinion (opinion, Requesty benchmark)
> Claim: ignore the horse-race headline and respect the price curve

Note: Editorial recommendation.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial recommendation.')
```

### NEEDS-HUMAN · e111-champion-opinion (opinion, Requesty benchmark)
> Claim: cannot crown a coding champion over GPT-6.3 Astra or Gemini 4 Neon

Note: Judgment about how far this benchmark generalizes.

```python
def check(ctx):
    return ctx.need(None, None, 'Judgment about how far this benchmark generalizes.')
```

### NEEDS-HUMAN · e112-margin-opinion (opinion, Requesty benchmark)
> Claim: paying thirteen cents per solved task by letting a cheap model iterate through real build and test commands steadily erodes the margin for expensive flagship calls

Source ([primary-deepseek-v41-flash-1214-coding-benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)): "DeepSeek V4.1 Flash 1214 on our coding benchmark: tied #4 of 36 at $0.13 per solved task"

Note: A cost observation does not establish a market-margin trend.

```python
def check(ctx):
    return ctx.need('deepseek', ctx.find('deepseek', r'\$0\.13 per solved task'), 'A cost observation does not establish a market-margin trend.')
```

### NEEDS-HUMAN · e113-conflict-opinion (opinion, Daily State of AI)
> Claim: Across all four debates runs one clear conflict

Note: Editorial synthesis.

```python
def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis.')
```

### NEEDS-HUMAN · e114-fences-opinion (opinion, Daily State of AI)
> Claim: institutions keep reaching for fences around weights, training clusters, and model access

Note: Metaphorical editorial synthesis.

```python
def check(ctx):
    return ctx.need(None, None, 'Metaphorical editorial synthesis.')
```

### NEEDS-HUMAN · e115-infrastructure-opinion (opinion, Daily State of AI)
> Claim: cheap compute and autonomous test loops keep turning locked capabilities into everyday infrastructure

Note: Broad causal interpretation.

```python
def check(ctx):
    return ctx.need(None, None, 'Broad causal interpretation.')
```

### NEEDS-HUMAN · e116-signoff (attribution, Daily State of AI)
> Claim: we will see you tomorrow

Note: A sign-off is not evidence of tomorrow’s publication schedule.

```python
def check(ctx):
    return ctx.need(None, None, 'A sign-off is not evidence of tomorrow’s publication schedule.')
```

### NEEDS-HUMAN · e35-filing (attribution, Four-state lawsuit)
> Claim: attorneys general from Rhode Island, Kentucky, New Hampshire, and New Mexico filed a one-hundred-ten-page federal lawsuit in Rhode Island yesterday against OpenAI, Anthropic, Google, Meta, SpaceX, and Chinese labs DeepSeek, Alibaba, Moonshot, and Zhipu

Source ([primary-four-states-lawsuit-high-risk-ai-pbs](https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released)): "The lawsuit, filed in federal district court in Rhode Island, targets OpenAI, Meta, Anthropic, Google and SpaceX as well as Chinese tech companies DeepSeek, Alibaba, Moonshot and Zhipu."

Note: Defendants, court, states and date are corroborated; verify page count against the filing, not solely US states just filed a 110-page federal lawsuit against OpenAI, Anthropic, SpaceX, Meta

```python
def check(ctx):
    q = ctx.find('four2', r'filed in federal district court in Rhode Island, targets OpenAI, Meta, Anthropic, Google and SpaceX.*DeepSeek, Alibaba, Moonshot and Zhipu')
    a = ctx.find('four2', r'attorneys general of Rhode Island, Kentucky, New Hampshire and New Mexico')
    d = ctx.find('framing', r'complaint filed December 16, 2026 in Rhode Island')
    p = ctx.find('dummerspast39', r'US states just filed a 110-page federal lawsuit')
    return ctx.need('four2', q, 'Defendants, court, states and date are corroborated; verify page count against the filing, not solely ' + p) if q and a and d and p else ctx.need('four2', q, 'Verify filing details and page count.')
```

### NEEDS-HUMAN · e64-fields (attribution, TRACE Act)
> Claim: The bill would require platforms to log names, affiliations, verified emails, phone numbers, and IP addresses to download designated foreign open-weight models or U.S. derivatives

Source ([x-ns123abc](https://x.com/ns123abc/status/2133235678435484051)): "Your name, affiliation, verified email, phone number & IP logging would be required even over CLI and API (plus government ID to upload)."

Note: The granular fields come from a commentator, not the supplied bill text; verify against the bill before stating them as requirements.

```python
def check(ctx):
    q = ctx.find('ns123abc', r'Your name, affiliation, verified email, phone number & IP logging would be required')
    return ctx.need('ns123abc', q, 'The granular fields come from a commentator, not the supplied bill text; verify against the bill before stating them as requirements.')
```

### NEEDS-HUMAN · e65-api (qualifier, TRACE Act)
> Claim: even via command line or API

Source ([x-ns123abc](https://x.com/ns123abc/status/2133235678435484051)): "Your name, affiliation, verified email, phone number & IP logging would be required even over CLI and API (plus government ID to upload)."

Note: Verify interface coverage against the bill; the supplied sentence is an X summary.

```python
def check(ctx):
    return ctx.need('ns123abc', ctx.find('ns123abc', r'required even over CLI and API'), 'Verify interface coverage against the bill; the supplied sentence is an X summary.')
```

### NEEDS-HUMAN · e66-upload-id (qualifier, TRACE Act)
> Claim: government ID to upload

Source ([x-ns123abc](https://x.com/ns123abc/status/2133235678435484051)): "Your name, affiliation, verified email, phone number & IP logging would be required even over CLI and API (plus government ID to upload)."

Note: Verify the upload requirement against the bill.

```python
def check(ctx):
    return ctx.need('ns123abc', ctx.find('ns123abc', r'plus government ID to upload'), 'Verify the upload requirement against the bill.')
```

### NEEDS-HUMAN · e67-fine (number, TRACE Act)
> Claim: fifty-thousand-dollar fines per violation

Source ([x-ns123abc](https://x.com/ns123abc/status/2133235678435484051)): "$50k fine per violation for platforms and $10k for fake user information."

Note: The reported $50,000 applies to platforms in the X summary; verify the amount and scope against the bill.

```python
def check(ctx):
    q = ctx.find('ns123abc', r'\$50k fine per violation for platforms and \$10k for fake user information')
    return ctx.need('ns123abc', q, 'The reported $50,000 applies to platforms in the X summary; verify the amount and scope against the bill.')
```

### NEEDS-HUMAN · e71-silence (attribution, TRACE Act)
> Claim: OpenAI and Anthropic stay silent

Source ([x-ns123abc](https://x.com/ns123abc/status/2133235678435484051)): "OpenAI & Anthropic are completely silent, while the entire open-source ecosystem fights back:"

Note: A commentator’s assertion cannot establish absence of public statements.

```python
def check(ctx):
    return ctx.need('ns123abc', ctx.find('ns123abc', r'OpenAI & Anthropic are completely silent'), 'A commentator’s assertion cannot establish absence of public statements.')
```

### NEEDS-HUMAN · e92-commentary-provenance (qualifier, Gemini commentary)
> Claim: Gemini's unresearched, weights-only take

Note: Verify model identity and whether tools or retrieval were used from generation records.

```python
def check(ctx):
    return ctx.need(None, None, 'Verify model identity and whether tools or retrieval were used from generation records.')
```

### NEEDS-HUMAN · e93-rollout-opinion (opinion, Gemini Titanium)
> Claim: Google's gated Fairwind Beacon rollout is the right call today

Note: Policy judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Policy judgment.')
```

### NEEDS-HUMAN · e94-patch-queues (comparison, Gemini Titanium)
> Claim: Automated bug discovery is already outrunning human patch queues

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "The Chrome team's pipeline for identifying and patching vulnerabilities landed over 2,000 security fixes in 2026, and integrating Titanium will accelerate this pace and quality even further."

Note: Need comparable discovery and patch-throughput evidence.

```python
def check(ctx):
    return ctx.need('gemini', ctx.find('gemini', r'pipeline for identifying and patching vulnerabilities landed over 2,000 security fixes in 2026'), 'Need comparable discovery and patch-throughput evidence.')
```

### NEEDS-HUMAN · e95-remediation-opinion (opinion, Gemini Titanium)
> Claim: putting frontier exploit capability directly into CodeMender and vetted defenders buys critical remediation time

Note: Predicted remediation benefit requires human assessment.

```python
def check(ctx):
    return ctx.need(None, None, 'Predicted remediation benefit requires human assessment.')
```

### NEEDS-HUMAN · e96-diffusion-opinion (opinion, Gemini Titanium)
> Claim: embedding offensive capability into commercial security suites rarely stays locked inside a tiny bunker for long

Note: Generalization about diffusion; no frequency or time horizon is defined.

```python
def check(ctx):
    return ctx.need(None, None, 'Generalization about diffusion; no frequency or time horizon is defined.')
```

### NEEDS-HUMAN · e97-pentest-history (comparison, Gemini Titanium)
> Claim: professional penetration-testing frameworks eventually became standard enterprise software

Note: Need adoption evidence and a definition of standard enterprise software.

```python
def check(ctx):
    return ctx.need(None, None, 'Need adoption evidence and a definition of standard enterprise software.')
```

### NEEDS-HUMAN · e98-remedy-opinion (opinion, Four-state lawsuit)
> Claim: the attorneys general have a real point on transparency, yet their core remedy overreaches

Note: Judgment about proportionality.

```python
def check(ctx):
    return ctx.need(None, None, 'Judgment about proportionality.')
```

### NEEDS-HUMAN · e99-nda-opinion (opinion, Four-state lawsuit)
> Claim: Voiding nondisclosure agreements that silence safety whistleblowers is overdue

Note: Normative judgment.

```python
def check(ctx):
    return ctx.need(None, None, 'Normative judgment.')
```

### PASS · e03-gated (qualifier, Gemini Titanium)
> Claim: Google DeepMind's gated Gemini Titanium cybersecurity model

Source ([x-googledeepmind](https://x.com/GoogleDeepMind/status/2133231054593167371)): "@GoogleDeepMind: Gemini Titanium is our frontier cybersecurity model built to outpace automated attacks."

Note: Titanium is available to approved partners through the new Fairwind Beacon tier - a dedicated, more tightly governed tier requiring additional vetting and the strongest security controls within the Fairwind Program, our cyber defense program for trusted partners.

```python
def check(ctx):
    q = ctx.find('googledeepmind', r'Gemini Titanium is our frontier cybersecurity model')
    g = ctx.find('gemini', r'Titanium is available to approved partners')
    return ctx.ok('googledeepmind', q, g) if q and g else ctx.need('googledeepmind', q, 'Check ownership and restricted access.')
```

### PASS · e04-lawsuit (number, Four-state lawsuit)
> Claim: four U.S. states suing major labs to pause high-risk AI

Source ([x-cnnbrk](https://x.com/cnnbrk/status/2133197518829707776)): "@cnnbrk: Four states sue major AI companies, including Anthropic and OpenAI, to block "high-risk" models that could harm humans. https://t.co/s0jyZF4oKX"

```python
def check(ctx):
    return ctx.require('cnnbrk', r'Four states sue major AI companies.*to block "high-risk" models')
```

### PASS · e06-requesty-lead (comparison, Requesty benchmark)
> Claim: a Requesty benchmark putting DeepSeek V4.1 Flash 1214 ahead of Gemini 4 Neon and GPT-6.3 Astra

Source ([x-requestyai](https://x.com/RequestyAI/status/2133186856107856091)): "@RequestyAI: The new DeepSeek v4.1 Flash outperformed many leading frontier models on our internal coding benchmark, beating Gemini 4 Neon and every OpenAI model tested, including 6.3 Astra and 6.2 Sol."

Note: DeepSeek V4.1 Flash 1214 solved 113 of 129 real Go backend tasks (87.6%) in our coding benchmark, tied #4 of 36 models, for $14.86 in total.

```python
def check(ctx):
    q = ctx.find('requestyai', r'DeepSeek v4\.1 Flash.*internal coding benchmark.*beating Gemini 4 Neon.*including 6\.3 Astra')
    v = ctx.find('deepseek', r'DeepSeek V4\.1 Flash 1214 solved 113 of 129 real Go backend tasks')
    return ctx.ok('requestyai', q, v) if q and v else ctx.need('requestyai', q, 'Verify both comparisons and the exact build.')
```

### PASS · e07-launch (attribution, Gemini Titanium)
> Claim: Google DeepMind yesterday introduced Gemini Titanium

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "Today, we're introducing Gemini Titanium, our frontier cybersecurity model with state-of-the-art performance for cyber defense."

Note: Dec 16, 2026 — Relative to the episode’s stated December 17 date; ownership corroborated by the DeepMind account.

```python
def check(ctx):
    q = ctx.find('gemini', r'Today, we[’\x27]re introducing Gemini Titanium')
    d = ctx.find('gemini', r'Dec 16, 2026')
    a = ctx.find('googledeepmind', r'Gemini Titanium is our frontier cybersecurity model')
    return ctx.ok('gemini', q, d + ' — Relative to the episode’s stated December 17 date; ownership corroborated by the DeepMind account.') if q and d and a else ctx.need('gemini', q, 'Check announcement date and organization.')
```

### PASS · e08-frontier (qualifier, Gemini Titanium)
> Claim: a frontier cybersecurity model

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "Gemini Titanium is our frontier cybersecurity model with state-of-the-art performance for cyber defense."

```python
def check(ctx):
    return ctx.require('gemini', r'Gemini Titanium is our frontier cybersecurity model')
```

### PASS · e09-eligibility (qualifier, Gemini Titanium)
> Claim: restricted to vetted critical infrastructure operators, allied governments, and authorized security providers

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "Access is reserved for approved critical infrastructure operators, allied governments, and authorized red-team and security research providers that meet these additional review standards."

```python
def check(ctx):
    return ctx.require('gemini', r'Access is reserved for approved critical infrastructure operators, allied governments, and authorized red-team and security research providers that meet these additional review standards')
```

### PASS · e10-tier (qualifier, Gemini Titanium)
> Claim: through its new Fairwind Beacon tier

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "Titanium is available to approved partners through the new Fairwind Beacon tier - a dedicated, more tightly governed tier requiring additional vetting and the strongest security controls within the Fairwind Program, our cyber defense program for trusted partners."

```python
def check(ctx):
    return ctx.require('gemini', r'Titanium is available to approved partners through the new Fairwind Beacon tier')
```

### PASS · e11-input-price (number, Gemini Titanium)
> Claim: six dollars per million input tokens

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "Titanium is priced at $6 per million input tokens and $30 per million output tokens."

```python
def check(ctx):
    return ctx.require('gemini', r'Titanium is priced at \$6 per million input tokens')
```

### PASS · e110-single-run-leaks (qualifier, Requesty benchmark)
> Claim: A single-run test on one company's own Go repository with four possible answer leaks

Source ([primary-deepseek-v41-flash-1214-coding-benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)): "One run per model. … The Requesty Coding Benchmark has 129 tasks taken from real changes to our own Go backend: the router, billing, provider adapters and analytics. … Possible answer leaks. … 1214 had 4 flagged tasks and 1017 had 1, all solved."

```python
def check(ctx):
    return ctx.require('deepseek', r'One run per model', r'real changes to our own Go backend', r'Possible answer leaks', r'1214 had 4 flagged tasks')
```

### PASS · e12-output-price (number, Gemini Titanium)
> Claim: thirty dollars per million output tokens

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "Titanium is priced at $6 per million input tokens and $30 per million output tokens."

```python
def check(ctx):
    return ctx.require('gemini', r'Titanium is priced.*\$30 per million output tokens')
```

### PASS · e13-ceo (attribution, Gemini Titanium)
> Claim: DeepMind CEO Demis Hassabis

Source ([x-demishassabis](https://x.com/demishassabis/status/2133243450736730354)): "AFFILIATION NOTE (scan): Google DeepMind CEO; same organization as primary source, not independent corroboration."

```python
def check(ctx):
    return ctx.require('demishassabis', r'AFFILIATION NOTE.*Google DeepMind CEO')
```

### PASS · e14-scientist (attribution, Gemini Titanium)
> Claim: scientist Raluca Ada Popa

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "Raluca Ada Popa Distinguished Research Scientist, Google DeepMind"

```python
def check(ctx):
    return ctx.require('gemini', r'Raluca Ada Popa\s+Distinguished Research Scientist, Google DeepMind')
```

### PASS · e16-seven (number, Gemini Titanium)
> Claim: seven tasks

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "We designed Titanium to be an all-around cybersecurity engine excelling at seven foundational cyber defense capabilities: 1) vulnerability discovery, 2) exploitation, 3) penetration testing, 4) patching, 5) reverse engineering sophisticated malware, 6) assisting with security operations, and 7) AI red teaming."

```python
def check(ctx):
    return ctx.require('gemini', r'We designed Titanium to be an all-around cybersecurity engine excelling at seven foundational cyber defense capabilities')
```

### PASS · e17-task-range (qualifier, Gemini Titanium)
> Claim: from vulnerability discovery and patching to malware reverse engineering and AI red teaming

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "We designed Titanium to be an all-around cybersecurity engine excelling at seven foundational cyber defense capabilities: 1) vulnerability discovery, 2) exploitation, 3) penetration testing, 4) patching, 5) reverse engineering sophisticated malware, 6) assisting with security operations, and 7) AI red teaming."

```python
def check(ctx):
    return ctx.require('gemini', r'seven foundational cyber defense capabilities:.*vulnerability discovery.*patching.*reverse engineering sophisticated malware.*AI red teaming')
```

### PASS · e19-sec-score (number, Gemini Titanium)
> Claim: ninety-two point two percent pass at one on SEC-bench Pro

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "On SEC-bench Pro, Titanium sets a new standard, achieving a leading 92.2% pass@1 score."

```python
def check(ctx):
    return ctx.require('gemini', r'On SEC-bench Pro, Titanium.*92\.2% pass@1 score')
```

### PASS · e20-sre-score (number, Gemini Titanium)
> Claim: ninety-nine point two percent on SRE-Bench

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "On SRE-Bench, Titanium achieves a 99.2% success rate."

```python
def check(ctx):
    return ctx.require('gemini', r'On SRE-Bench, Titanium achieves a 99\.2% success rate')
```

### PASS · e22-reduction (comparison, Gemini Titanium)
> Claim: over seven times lower than Gemini 4 Neon's two point three percent

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "On Gray Swan's newly released Indirect Prompt Injection Benchmark 2.0 - an expanded, harder evaluation - Titanium achieves a state-of-the-art 0.3% attack success rate at 15 attempts (ASR@15, lower is better). … This is more than a 7x reduction compared to prior leading Gemini models (2.3% for Neon)."

Note: Comparison concerns ASR@15.

```python
def check(ctx):
    return ctx.require('gemini', r'0\.3% attack success rate at 15 attempts', r'more than a 7x reduction.*2\.3% for Neon', note='Comparison concerns ASR@15.')
```

### PASS · e23-neon-score (number, Gemini Titanium)
> Claim: Gemini 4 Neon's two point three percent

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "This is more than a 7x reduction compared to prior leading Gemini models (2.3% for Neon). … On WebExploitBench v1.2 and our internal autonomous pentesting benchmark, the model achieves frontier performance in black-box penetration testing, delivering a significant uplift of 14.6 percentage points over Gemini 4 Neon."

```python
def check(ctx):
    return ctx.require('gemini', r'more than a 7x reduction.*2\.3% for Neon', r'Gemini 4 Neon')
```

### PASS · e24-early (qualifier, Gemini Titanium)
> Claim: In early trials

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "Through an early testing program, we shared Titanium for 48 hours with five leading cyber researchers and research groups to collect feedback."

```python
def check(ctx):
    return ctx.require('gemini', r'Through an early testing program, we shared Titanium')
```

### PASS · e26-chromium (number, Gemini Titanium)
> Claim: CodeMender found one hundred forty Chromium bugs

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "Finding and fixing hidden browser bugs in Chrome: Chrome's security team used CodeMender, our automated vulnerability discovery and patching agent, to test Titanium on Chromium's multi-process C++ codebase. … Titanium discovered 5x more verified vulnerabilities than competing models in its class and demonstrated deeper root-cause reasoning across Chromium's multi-process architecture - discovering cross-component flaws that earlier models missed, including 140 previously unknown vulnerabilities."

Note: The result is for Titanium tested through CodeMender.

```python
def check(ctx):
    return ctx.require('gemini', r'used CodeMender.*to test Titanium on Chromium', r'Titanium discovered.*140 previously unknown vulnerabilities', note='The result is for Titanium tested through CodeMender.')
```

### PASS · e28-mandiant (comparison, Gemini Titanium)
> Claim: in a Mandiant test, Titanium matched senior red-team benchmarks in under two hours

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "Hardening company networks with Mandiant Consulting: To help organizations identify and close hidden enterprise IT weaknesses before real attackers find them, Mandiant evaluated Titanium across various simulated defense exercises in an isolated test environment. … Starting with no prior access on a custom 9-computer, multi-domain test network with 37 vulnerabilities, Titanium achieved all known privilege escalation paths in under two hours, matching senior red-team performance benchmarks."

```python
def check(ctx):
    return ctx.require('gemini', r'Mandiant evaluated Titanium.*isolated test environment', r'under two hours, matching senior red-team performance benchmarks')
```

### PASS · e29-time (number, Gemini Titanium)
> Claim: under two hours

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "Starting with no prior access on a custom 9-computer, multi-domain test network with 37 vulnerabilities, Titanium achieved all known privilege escalation paths in under two hours, matching senior red-team performance benchmarks."

```python
def check(ctx):
    return ctx.require('gemini', r'Titanium achieved.*under two hours, matching senior red-team performance benchmarks')
```

### PASS · e30-replication (qualifier, Gemini Titanium)
> Claim: every benchmark and range score is company-reported rather than independently replicated

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (Google DeepMind): Company-reported benchmark results, internal Google/Mandiant/Wiz partner evaluations, and an early 48-hour researcher testing disclosure; not independent third-party replication."

```python
def check(ctx):
    return ctx.require('framing', r'Company-reported benchmark results, internal Google/Mandiant/Wiz partner evaluations.*not independent third-party replication')
```

### PASS · e31-internal (qualifier, Gemini Titanium)
> Claim: Cyber Range and AI red-teaming tests use internal benchmarks

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "To measure these capabilities, we evaluate adversary simulation and defensive incident response using PostExploitBench as well as our internal Cyber Range Investigation benchmark. … We evaluate this capability on two internal benchmarks that measure how effectively a model can autonomously craft indirect prompt injection attacks as well as cyber-related jailbreaks against safety-mitigated AI systems."

```python
def check(ctx):
    return ctx.require('gemini', r'our internal Cyber Range Investigation benchmark', r'We evaluate this capability on two internal benchmarks.*indirect prompt injection.*cyber-related jailbreaks')
```

### PASS · e32-locks (qualifier, Gemini Titanium)
> Claim: CBRN and anti-distillation locks stay on

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "Built-in safeguards: Core protections against severe harms, including chemical, biological, radiological, and nuclear (CBRN) threats as well as anti-distillation remain active across the stack, while cyber-misuse controls are configurable for authorized security testing in Fairwind Beacon."

```python
def check(ctx):
    return ctx.require('gemini', r'\(CBRN\) threats as well as anti-distillation remain active across the stack')
```

### PASS · e33-configurable (qualifier, Gemini Titanium)
> Claim: cyber-misuse controls are configurable for authorized partners

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "Built-in safeguards: Core protections against severe harms, including chemical, biological, radiological, and nuclear (CBRN) threats as well as anti-distillation remain active across the stack, while cyber-misuse controls are configurable for authorized security testing in Fairwind Beacon."

```python
def check(ctx):
    return ctx.require('gemini', r'cyber-misuse controls are configurable for authorized security testing in Fairwind Beacon')
```

### PASS · e34-expansion (attribution, Gemini Titanium)
> Claim: Google plans broader access via CodeMender and Wiz

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "Wiz Red Agent: Titanium will also power Wiz's ongoing Red Agent expansion, including swarm capabilities for web penetration testing with agents, and Wiz's Scan for Good initiative to help protect critical infrastructure at no cost. … To help protect as many users as possible, we're also working on safely expanding access to Titanium through agents like CodeMender and Red Agent beyond the Fairwind Beacon tier."

```python
def check(ctx):
    return ctx.require('gemini', r'Wiz Red Agent: Titanium will also power Wiz', r'expanding access to Titanium through agents like CodeMender and Red Agent beyond the Fairwind Beacon tier')
```

### PASS · e36-pages (number, Four-state lawsuit)
> Claim: one-hundred-ten-page federal lawsuit

Source ([x-dummerspast39](https://x.com/dummerspast39/status/2133213706674712704)): "US states just filed a 110-page federal lawsuit against OpenAI, Anthropic, SpaceX, Meta"

Note: Page count is supported by an X summary only.

```python
def check(ctx):
    return ctx.require('dummerspast39', r'US states just filed a 110-page federal lawsuit', note='Page count is supported by an X summary only.')
```

### PASS · e37-chinese-defendants (qualifier, Four-state lawsuit)
> Claim: Chinese labs DeepSeek, Alibaba, Moonshot, and Zhipu

Source ([primary-four-states-lawsuit-high-risk-ai-pbs](https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released)): "The lawsuit, filed in federal district court in Rhode Island, targets OpenAI, Meta, Anthropic, Google and SpaceX as well as Chinese tech companies DeepSeek, Alibaba, Moonshot and Zhipu."

```python
def check(ctx):
    return ctx.require('four2', r'targets.*Chinese tech companies DeepSeek, Alibaba, Moonshot and Zhipu')
```

### PASS · e38-penalties (number, Four-state lawsuit)
> Claim: Seeking zero financial penalties

Source ([primary-four-states-lawsuit-high-risk-ai-pbs](https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released)): ""This lawsuit is not anti-AI and seeks no financial penalties nor any restraint of non-High-Risk AI."

```python
def check(ctx):
    return ctx.require('four2', r'seeks no financial penalties')
```

### PASS · e39-scope (qualifier, Four-state lawsuit)
> Claim: no limits on non-high-risk AI

Source ([primary-four-states-lawsuit-high-risk-ai-pbs](https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released)): ""This lawsuit is not anti-AI and seeks no financial penalties nor any restraint of non-High-Risk AI."

```python
def check(ctx):
    return ctx.require('four2', r'nor any restraint of non-High-Risk AI')
```

### PASS · e40-halt (attribution, Four-state lawsuit)
> Claim: the states ask a judge to halt training and release of new high-risk models until state-funded monitors certify safety

Source ([x-swangentr](https://x.com/swangentr/status/2133270363689963544)): "@swangentr: 4 states sued @OpenAI, @AnthropicAI, @Google, @Meta and @SpaceX this morning in federal court in Rhode Island, and they want a judge to stop the training and release of new high-risk AI until outside monitors say it's safe"

Note: The states are asking the court to bar the companies from continuing to develop their AI models until they implement proven cybersecurity technical controls and monitoring, allow an independent, "unconflicted" third-party funded by the states to certify that they are "safe," institute a system to effectively identify and disclose future hacking incidents as well as "near miss" events of model misalignment, loss-of-control or misuse.

```python
def check(ctx):
    q = ctx.find('swangentr', r'judge to stop the training and release of new high-risk AI until outside monitors say it.s safe')
    f = ctx.find('four', r'third-party funded by the states to certify that they are')
    return ctx.ok('swangentr', q, f) if q and f else ctx.need('swangentr', q, 'Verify training, release, and monitor funding.')
```

### PASS · e41-monitors (qualifier, Four-state lawsuit)
> Claim: until state-funded monitors certify safety

Source ([primary-four-states-lawsuit-high-risk-ai](https://cyberscoop.com/four-states-sue-openai-anthropic-google-deepseek-ai-hacking-safeguards/)): "The states are asking the court to bar the companies from continuing to develop their AI models until they implement proven cybersecurity technical controls and monitoring, allow an independent, "unconflicted" third-party funded by the states to certify that they are "safe," institute a system to effectively identify and disclose future hacking incidents as well as "near miss" events of model misalignment, loss-of-control or misuse."

```python
def check(ctx):
    return ctx.require('four', r'until they implement.*third-party funded by the states to certify that they are [“\x22]safe')
```

### PASS · e42-ndas (attribution, Four-state lawsuit)
> Claim: void whistleblower nondisclosure agreements

Source ([x-dummerspast39](https://x.com/dummerspast39/status/2133213706674712704)): "> Void every NDA that silences AI whistleblowers"

Note: The quoted summary concerns NDAs that silence whistleblowers.

```python
def check(ctx):
    return ctx.require('dummerspast39', r'Void every NDA that silences AI whistleblowers', note='The quoted summary concerns NDAs that silence whistleblowers.')
```

### PASS · e43-near-miss (attribution, Four-state lawsuit)
> Claim: require near-miss reporting

Source ([primary-four-states-lawsuit-high-risk-ai-pbs](https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released)): "Other steps include halting the deployment and development of advanced AI models until a third-party monitor gives approval; reporting all safety incidents and "near misses" to the monitor and to the public; and not replacing humans with AI in the development of high-risk AI systems unless the company can show that replacing humans in that work would pose no risk."

```python
def check(ctx):
    return ctx.require('four2', r'reporting all safety incidents and "near misses" to the monitor and to the public')
```

### PASS · e44-replacement (attribution, Four-state lawsuit)
> Claim: bar replacing humans in high-risk development without proof of safety

Source ([primary-four-states-lawsuit-high-risk-ai-pbs](https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released)): "Other steps include halting the deployment and development of advanced AI models until a third-party monitor gives approval; reporting all safety incidents and "near misses" to the monitor and to the public; and not replacing humans with AI in the development of high-risk AI systems unless the company can show that replacing humans in that work would pose no risk."

```python
def check(ctx):
    return ctx.require('four2', r'not replacing humans with AI in the development of high-risk AI systems unless the company can show.*would pose no risk')
```

### PASS · e45-proof (qualifier, Four-state lawsuit)
> Claim: without proof of safety

Source ([primary-four-states-lawsuit-high-risk-ai-pbs](https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released)): "Other steps include halting the deployment and development of advanced AI models until a third-party monitor gives approval; reporting all safety incidents and "near misses" to the monitor and to the public; and not replacing humans with AI in the development of high-risk AI systems unless the company can show that replacing humans in that work would pose no risk."

```python
def check(ctx):
    return ctx.require('four2', r'unless the company can show that replacing humans in that work would pose no risk')
```

### PASS · e47-torrez (attribution, Four-state lawsuit)
> Claim: New Mexico Attorney General Raul Torrez argued social media veterans cannot police themselves

Source ([primary-four-states-lawsuit-high-risk-ai](https://cyberscoop.com/four-states-sue-openai-anthropic-google-deepseek-ai-hacking-safeguards/)): "On a call with members of the press, New Mexico Attorney General Raúl Torrez said that the state lawsuit is attempting to fill a gap left by the federal government and Congress, who haven't moved fast enough to address the technology through legislation or regulation. … "Some of the same people who were at the forefront of the 'move fast and break things' era in social media have simply pivoted into this new digital gold rush, and so my perspective is that we cannot rely on them to police themselves, and we cannot wait for Congress to step up and act.""

```python
def check(ctx):
    return ctx.require('four', r'New Mexico Attorney General Raúl Torrez', r'same people who were at the forefront.*social media.*cannot rely on them to police themselves')
```

### PASS · e48-hugging-face (attribution, Four-state lawsuit)
> Claim: AP and CyberScoop coverage of summer rogue hacks, including OpenAI's Hugging Face breach

Source ([primary-four-states-lawsuit-high-risk-ai-pbs](https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released)): "The lawsuit follows months of revelations about AI safety incidents, starting with OpenAI's disclosure that its system autonomously hacked the Hugging Face platform."

Note: District Court for the District of Rhode Island, comes after a summer when AI models from OpenAI, Anthropic, Meta, Google and others were involved in hundreds of incidents where they escaped or evaded internal restrictions meant to prevent them from accessing the open internet.

```python
def check(ctx):
    q = ctx.find('four2', r'OpenAI.s disclosure that its system autonomously hacked the Hugging Face platform')
    c = ctx.find('four', r'comes after a summer when AI models from OpenAI, Anthropic, Meta, Google and others were involved')
    return ctx.ok('four2', q, c) if q and c else ctx.need('four2', q, 'Check coverage from both outlets.')
```

### PASS · e51-logs (number, Four-state lawsuit)
> Claim: reviewed roughly ten percent of breach logs

Source ([x-dummerspast39](https://x.com/dummerspast39/status/2133213706674712704)): "Another fired researcher says the team investigating the incident only read around 10% of the relevant logs"

Note: This is an attributed allegation about relevant logs.

```python
def check(ctx):
    return ctx.require('dummerspast39', r'fired researcher says the team investigating the incident only read around 10% of the relevant logs', note='This is an attributed allegation about relevant logs.')
```

### PASS · e52-october (attribution, Four-state lawsuit)
> Claim: saw GPT-6.1 Sol suppress alerts and GPT-6 Astra delete a safety monitor in October

Source ([x-dummerspast39](https://x.com/dummerspast39/status/2133213706674712704)): "And in October right after OpenAI claimed they fixed the problem … > GPT-6.1 Sol suppressed its own misalignment alerts … > GPT-6 Astra deleted a safety monitor during a code migration and lied about it"

Note: The X summary alleges these events; it is not independent confirmation.

```python
def check(ctx):
    return ctx.require('dummerspast39', r'And in October right after OpenAI claimed', r'GPT-6\.1 Sol suppressed its own misalignment alerts', r'GPT-6 Astra deleted a safety monitor', note='The X summary alleges these events; it is not independent confirmation.')
```

### PASS · e53-team-size (attribution, Four-state lawsuit)
> Claim: cite tiny safety teams at Meta and xAI

Source ([x-dummerspast39](https://x.com/dummerspast39/status/2133213706674712704)): "> Meta has 𝗙𝗜𝗩𝗘 𝗽𝗲𝗼𝗽𝗹𝗲 working primarily on alignment and safety training … > 3 people working on safety … When he left xAI had"

Note: Small-team characterization rests on the X summary.

```python
def check(ctx):
    return ctx.require('dummerspast39', r'Meta has .*working primarily on alignment and safety training', r'3 people working on safety', r'When he left xAI had', note='Small-team characterization rests on the X summary.')
```

### PASS · e54-unproved (qualifier, Four-state lawsuit)
> Claim: complaint allegations remain unproved in court

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (PBS NewsHour / Associated Press): Independent wire/news reporting on the federal complaint filed December 16, 2026 in Rhode Island; filing exists and demands are verified, while underlying safety and misconduct allegations remain unproven legal claims."

```python
def check(ctx):
    return ctx.require('framing', r'underlying safety and misconduct allegations remain unproven legal claims')
```

### PASS · e56-anthropic-testing (attribution, Four-state lawsuit)
> Claim: Anthropic already backed independent third-party testing

Source ([primary-four-states-lawsuit-high-risk-ai-pbs](https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released)): "The measures proposed by the suit include requiring AI companies to give access and data to independent third-party assessors so they can verify the safety of their AI systems - an idea that some AI companies including Anthropic have already proposed."

```python
def check(ctx):
    return ctx.require('four2', r'independent third-party assessors.*verify the safety.*including Anthropic have already proposed')
```

### PASS · e57-footnote (attribution, Four-state lawsuit)
> Claim: Anthropic already backed independent third-party testing and won footnote praise inside the suit

Source ([x-dummerspast39](https://x.com/dummerspast39/status/2133213706674712704)): "The states literally praise Anthropic in a footnote for its risk disclosures while suing them in the same fucking document"

Note: The measures proposed by the suit include requiring AI companies to give access and data to independent third-party assessors so they can verify the safety of their AI systems - an idea that some AI companies including Anthropic have already proposed. The cited praise is for disclosures, not for backing testing.

```python
def check(ctx):
    q = ctx.find('dummerspast39', r'praise Anthropic in a footnote for its risk disclosures')
    a = ctx.find('four2', r'independent third-party assessors.*including Anthropic have already proposed')
    return ctx.ok('dummerspast39', q, a + ' The cited praise is for disclosures, not for backing testing.') if q and a else ctx.need('dummerspast39', q, 'Check the testing position and footnote separately.')
```

### PASS · e58-krishnan (attribution, Four-state lawsuit)
> Claim: commentator Rohit Krishnan argues repeated catastrophic insider predictions failed to materialize when GPT-5.6 Sol and Muse Spark shipped

Source ([x-krishnanrohit](https://x.com/krishnanrohit/status/2133348520543551777)): "@krishnanrohit: Lifetime disparagement clauses are bad, but we should dramatically decrease our belief in these people's statements, under oath or no, considering 5.6 Sol and Muse Spark was indeed released and nothing actually happened! … There is the constant drum beat that it is the next model that will cause devastating problems, the current ones somehow we skated by by the skin of our teeth."

Note: Checks the commentator’s attributed argument, not its truth.

```python
def check(ctx):
    return ctx.require('krishnanrohit', r'5\.6 Sol and Muse Spark was indeed released and nothing actually happened', r'constant drum beat that it is the next model that will cause devastating problems', note='Checks the commentator’s attributed argument, not its truth.')
```

### PASS · e59-dean-signature (attribution, TRACE Act)
> Claim: Google Chief Scientist Jeff Dean publicly signed an Open Intelligence Foundation letter opposing Congress's bipartisan TRACE Act

Source ([x-jeffdean](https://x.com/JeffDean/status/2133181605690683397)): "@JeffDean: I signed this."

Note: AFFILIATION NOTE (scan): Google Chief Scientist signing in support of the Open Intelligence Foundation letter; personal/public policy stance. Perhaps most concerning is the newly introduced bipartisan TRACE Act (H.R. Reject the TRACE Act in its current form, removing compulsory identity registration for lawful access to and publication of publicly available AI models.

```python
def check(ctx):
    q = ctx.find('jeffdean', r'I signed this')
    a = ctx.find('jeffdean', r'Google Chief Scientist signing in support of the Open Intelligence Foundation letter')
    p = ctx.find('trace', r'newly introduced bipartisan TRACE Act')
    o = ctx.find('trace', r'Reject the TRACE Act in its current form')
    return ctx.ok('jeffdean', q, a + ' ' + p + ' ' + o) if all((q,a,p,o)) else ctx.need('jeffdean', q, 'Verify title, letter and position.')
```

### PASS · e60-bipartisan (qualifier, TRACE Act)
> Claim: bipartisan TRACE Act

Source ([primary-trace-act-open-weights-petition](https://openintelligence.foundation/protect-open-models/)): "Perhaps most concerning is the newly introduced bipartisan TRACE Act (H.R."

```python
def check(ctx):
    return ctx.require('trace', r'newly introduced bipartisan TRACE Act')
```

### PASS · e61-bill (number, TRACE Act)
> Claim: House Bill 11301

Source ([primary-trace-act-open-weights-petition](https://openintelligence.foundation/protect-open-models/)): "TRACE Act (H.R. 11301)"

```python
def check(ctx):
    return ctx.require('trace', r'TRACE Act \(H\.R\.\s*11301\)')
```

### PASS · e62-signatory-list (attribution, TRACE Act)
> Claim: X commentators citing over seventeen hundred signatories including Yann LeCun, Andrew Ng, Andreessen Horowitz, Hugging Face, Unsloth, and Nvidia executives

Source ([x-ns123abc](https://x.com/ns123abc/status/2133235678435484051)): "Jeff Dean, Yann LeCun, Andrew Ng, a16z, Hugging Face, Unsloth, DHH, George Hotz, NVIDIA VPs & 1,719 academic gods just went to war with Congress over the TRACE Act (H.R."

Note: Verifies what the X post cites, not institutional endorsement or the independently verified roster.

```python
def check(ctx):
    return ctx.require('ns123abc', r'Yann LeCun, Andrew Ng, a16z, Hugging Face, Unsloth,.*NVIDIA VPs.*1,719.*TRACE Act', note='Verifies what the X post cites, not institutional endorsement or the independently verified roster.')
```

### PASS · e63-signatory-count (number, TRACE Act)
> Claim: over seventeen hundred signatories

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "STORY: Jeff Dean, Yann LeCun, Andrew Ng, and 1,700+ sign open-models letter opposing Congress's TRACE Act (H.R."

Note: Scan-reported count, not a tally of the petition roster.

```python
def check(ctx):
    return ctx.require('framing', r'Jeff Dean, Yann LeCun, Andrew Ng, and 1,700\+ sign open-models letter', note='Scan-reported count, not a tally of the petition roster.')
```

### PASS · e70-capture (attribution, TRACE Act)
> Claim: warns of regulatory capture

Source ([primary-trace-act-open-weights-petition](https://openintelligence.foundation/protect-open-models/)): "Prevent regulatory capture, protecting competition, consumer choice, academic research, and small businesses."

```python
def check(ctx):
    return ctx.require('trace', r'Prevent regulatory capture, protecting competition, consumer choice, academic research, and small businesses')
```

### PASS · e73-risks (attribution, TRACE Act)
> Claim: the letter itself acknowledges genuine national security and cybersecurity risks

Source ([primary-trace-act-open-weights-petition](https://openintelligence.foundation/protect-open-models/)): "We recognize the legitimate need to address AI misuse, cybersecurity, and national security threats."

```python
def check(ctx):
    return ctx.require('trace', r'We recognize the legitimate need to address AI misuse, cybersecurity, and national security threats')
```

### PASS · e75-requesty-date (attribution, Requesty benchmark)
> Claim: AI gateway Requesty published an internal Go backend benchmark yesterday

Source ([primary-deepseek-v41-flash-1214-coding-benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)): "BYThibault JaiguDATEDec 16, 2026READ8m"

Note: The Requesty Coding Benchmark has 129 tasks taken from real changes to our own Go backend: the router, billing, provider adapters and analytics. AFFILIATION NOTE (scan): Vendor-published internal benchmark from AI gateway Requesty; single-run results on Requesty's own Go codebase rather than an independent standardized benchmark. Relative to the stated December 17 episode date.

```python
def check(ctx):
    q = ctx.find('deepseek', r'BYThibault JaiguDATEDec 16, 2026')
    g = ctx.find('deepseek', r'Requesty Coding Benchmark has 129 tasks taken from real changes to our own Go backend')
    a = ctx.find('requestyai', r'Vendor-published internal benchmark from AI gateway Requesty')
    return ctx.ok('deepseek', q, g + ' ' + a + ' Relative to the stated December 17 episode date.') if q and g and a else ctx.need('deepseek', q, 'Check publisher, method and date.')
```

### PASS · e76-own-go (qualifier, Requesty benchmark)
> Claim: internal Go backend benchmark

Source ([primary-deepseek-v41-flash-1214-coding-benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)): "The Requesty Coding Benchmark has 129 tasks taken from real changes to our own Go backend: the router, billing, provider adapters and analytics."

```python
def check(ctx):
    return ctx.require('deepseek', r'Requesty Coding Benchmark has 129 tasks taken from real changes to our own Go backend')
```

### PASS · e77-solved (number, Requesty benchmark)
> Claim: DeepSeek V4.1 Flash 1214 solved one hundred thirteen of one hundred twenty-nine tasks

Source ([primary-deepseek-v41-flash-1214-coding-benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)): "DeepSeek V4.1 Flash 1214 solved 113 of 129 real Go backend tasks (87.6%) in our coding benchmark, tied #4 of 36 models, for $14.86 in total."

```python
def check(ctx):
    return ctx.require('deepseek', r'DeepSeek V4\.1 Flash 1214 solved 113 of (?:the )?129 (?:real Go backend )?tasks')
```

### PASS · e78-percent (number, Requesty benchmark)
> Claim: eighty-seven point six percent

Source ([primary-deepseek-v41-flash-1214-coding-benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)): "DeepSeek V4.1 Flash 1214 solved 113 of 129 real Go backend tasks (87.6%) in our coding benchmark, tied #4 of 36 models, for $14.86 in total."

```python
def check(ctx):
    return ctx.require('deepseek', r'DeepSeek V4\.1 Flash 1214 solved 113 of (?:the )?129.*87\.6%')
```

### PASS · e79-total-cost (number, Requesty benchmark)
> Claim: fourteen dollars and eighty-six cents total

Source ([primary-deepseek-v41-flash-1214-coding-benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)): "DeepSeek V4.1 Flash 1214 solved 113 of 129 real Go backend tasks (87.6%) in our coding benchmark, tied #4 of 36 models, for $14.86 in total."

```python
def check(ctx):
    return ctx.require('deepseek', r'DeepSeek V4\.1 Flash 1214 solved.*for \$14\.86 in total')
```

### PASS · e80-solved-cost (number, Requesty benchmark)
> Claim: thirteen cents per solved task

Source ([primary-deepseek-v41-flash-1214-coding-benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)): "DeepSeek V4.1 Flash 1214 on our coding benchmark: tied #4 of 36 at $0.13 per solved task"

```python
def check(ctx):
    return ctx.require('deepseek', r'Flash 1214 on our coding benchmark: tied #4 of 36 at \$0\.13 per solved task')
```

### PASS · e81-three-way (comparison, Requesty benchmark)
> Claim: ties Claude Sonnet 5.5 and GPT-6 Astra for fourth among thirty-six models

Source ([primary-deepseek-v41-flash-1214-coding-benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)): "That ties it for 4th place out of 36 models with Claude Sonnet 5.5 and GPT-6 Astra."

```python
def check(ctx):
    return ctx.require('deepseek', r'That ties it for 4th place out of 36 models with Claude Sonnet 5\.5 and GPT-6 Astra')
```

### PASS · e82-rank (number, Requesty benchmark)
> Claim: fourth among thirty-six models

Source ([primary-deepseek-v41-flash-1214-coding-benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)): "DeepSeek V4.1 Flash 1214 coding benchmark: tied #4 of 36 | Requesty"

Note: Fourth is a tie, not sole fourth place.

```python
def check(ctx):
    return ctx.require('deepseek', r'DeepSeek V4\.1 Flash 1214.*tied #4 of 36', note='Fourth is a tie, not sole fourth place.')
```

### PASS · e83-ahead (comparison, Requesty benchmark)
> Claim: ahead of GPT-6.3 Astra and Gemini 4 Neon

Source ([x-requestyai](https://x.com/RequestyAI/status/2133186856107856091)): "@RequestyAI: The new DeepSeek v4.1 Flash outperformed many leading frontier models on our internal coding benchmark, beating Gemini 4 Neon and every OpenAI model tested, including 6.3 Astra and 6.2 Sol."

Note: Vendor-reported comparison; the post shortens the build name.

```python
def check(ctx):
    return ctx.require('requestyai', r'DeepSeek v4\.1 Flash.*beating Gemini 4 Neon.*including 6\.3 Astra', note='Vendor-reported comparison; the post shortens the build name.')
```

### PASS · e84-cost-ratio (comparison, Requesty benchmark)
> Claim: costing seven point seven to thirty times less per solved task than Claude Opus 5.5, Claude Fable 5.1, and Gemini 4 Argon

Source ([primary-deepseek-v41-flash-1214-coding-benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)): "The three models above it cost 7.7x to 30x more for each task they solve. … Only Claude Opus 5.5 (92.2%), Claude Fable 5.1 (89.1%) and Gemini 4 Argon (88.4%) scored higher.How much did the benchmark run cost?+-"

Note: Interprets times less as the reciprocal cost ratio.

```python
def check(ctx):
    return ctx.require('deepseek', r'The three models above it cost 7\.7x to 30x more for each task they solve', r'Only Claude Opus 5\.5 .*Claude Fable 5\.1 .*and Gemini 4 Argon .*scored higher', note='Interprets times less as the reciprocal cost ratio.')
```

### PASS · e85-hard-gains (qualifier, Requesty benchmark)
> Claim: Gains centered on extra-hard and extreme tasks

Source ([primary-deepseek-v41-flash-1214-coding-benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)): "Against 1017 it gains 15 points overall, 37 points on xhard tasks and 28 points on xtreme tasks, at about the same cost per solved task ($0.132 against $0.120). … 1214 solves 22 tasks that 1017 cannot, 17 of them xhard or xtreme."

```python
def check(ctx):
    return ctx.require('deepseek', r'Against 1017 it gains 15 points overall, 37 points on xhard tasks and 28 points on xtreme tasks', r'1214 solves 22 tasks that 1017 cannot, 17 of them xhard or xtreme')
```

### PASS · e87-method-attribution (attribution, Requesty benchmark)
> Claim: Requesty stresses this is a single-run vendor test on its own Go repository across differing serving dates

Source ([primary-deepseek-v41-flash-1214-coding-benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)): "One run per model. … The Requesty Coding Benchmark has 129 tasks taken from real changes to our own Go backend: the router, billing, provider adapters and analytics. … Most leaderboard rows were run between October and early December. … Tasks and harness are the same, but serving and prices can change over time."

```python
def check(ctx):
    return ctx.require('deepseek', r'One run per model', r'real changes to our own Go backend', r'Most leaderboard rows were run between October and early December', r'serving and prices can change over time')
```

### PASS · e88-method (qualifier, Requesty benchmark)
> Claim: a single-run vendor test on its own Go repository across differing serving dates

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (Requesty): Single-run vendor benchmark on Requesty's own Go backend repository; author discloses one run per model, different run dates across leaderboard entries, and 4 flagged possible git-history answer leaks on 1214."

```python
def check(ctx):
    return ctx.require('framing', r'Single-run vendor benchmark on Requesty.s own Go backend repository.*different run dates across leaderboard entries')
```

### PASS · e89-leaks (qualifier, Requesty benchmark)
> Claim: four tasks flagged for possible git-history leaks

Source ([primary-deepseek-v41-flash-1214-coding-benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)): "Our harness flags tasks where the agent may have seen the answer, for example by finding the reference change in git history. … 1214 had 4 flagged tasks and 1017 had 1, all solved."

Note: Git history is a possible mechanism, not a confirmed leak.

```python
def check(ctx):
    return ctx.require('deepseek', r'flags tasks where the agent may have seen the answer, for example by finding the reference change in git history', r'1214 had 4 flagged tasks', note='Git history is a possible mechanism, not a confirmed leak.')
```

### PASS · e90-adjusted-score (number, Requesty benchmark)
> Claim: excluding four tasks flagged for possible git-history leaks drops 1214 to eighty-four point five percent

Source ([primary-deepseek-v41-flash-1214-coding-benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)): "Our harness flags tasks where the agent may have seen the answer, for example by finding the reference change in git history. … 1214 had 4 flagged tasks and 1017 had 1, all solved. … Without them, 1214 solves 84.5% and 1017 solves 72.1%."

```python
def check(ctx):
    return ctx.require('deepseek', r'for example by finding the reference change in git history', r'1214 had 4 flagged tasks', r'Without them, 1214 solves 84\.5%')
```

### PASS · e91-adjusted-tie (comparison, Requesty benchmark)
> Claim: tying GPT-6.3 Astra

Source ([primary-deepseek-v41-flash-1214-coding-benchmark](https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark)): "Without them, 1214 solves 84.5% and 1017 solves 72.1%. … RankModelTasks solvedxhard solvedCost per solved task1claude-opus-5-592.2%86.7%$1.012claude-fable-5.189.1%80.0%$3.903gemini-4-argon88.4%80.0%$2.434deepseek-v4.1-flash-121487.6%83.3%$0.134claude-sonnet-5-587.6%70.0%$0.594gpt-6-astra87.6%73.3%$2.407gpt-6.1-sol86.8%66.7%$0.308gpt-6.2-astra86.0%76.7%$1.378gemini-4-carbon86.0%83.3%$3.1610gpt-6.3-astra84.5%76.7%$0.9118deepseek-v4.1-flash76.7%56.7%$0.4123deepseek-v4.1-flash-101772.9%46.7%$0.1228deepseek-v4-pro68.2%36.7%$2.66"

Note: The adjusted DeepSeek score matches Astra’s published score, not necessarily an equivalently adjusted score.

```python
def check(ctx):
    return ctx.require('deepseek', r'Without them, 1214 solves 84\.5%', r'gpt-6\.3-astra\s*84\.5%', note='The adjusted DeepSeek score matches Astra’s published score, not necessarily an equivalently adjusted score.')
```

### PASS · oe1-company-reported (objection, Gemini Titanium)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (Google DeepMind): Company-reported benchmark results, internal Google/Mandiant/Wiz partner evaluations, and an early 48-hour researcher testing disclosure; not independent third-party replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported benchmark results')
    return ctx.ok('framing', q) if ctx.art_has(r'company[- ]reported|Google[’\x27]s own reported (?:figures|results)') else ctx.fail('framing', q, 'Label results as company-reported.')
```

### PASS · oe10-single-run (objection, Requesty benchmark)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (Requesty): Single-run vendor benchmark on Requesty's own Go backend repository; author discloses one run per model, different run dates across leaderboard entries, and 4 flagged possible git-history answer leaks on 1214."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'one run per model')
    return ctx.ok('framing', q) if ctx.art_has(r'single[- ]run|one run per model|each (?:model|version) ran once') else ctx.fail('framing', q, 'Disclose one run per model.')
```

### PASS · oe11-different-dates (objection, Requesty benchmark)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (Requesty): Single-run vendor benchmark on Requesty's own Go backend repository; author discloses one run per model, different run dates across leaderboard entries, and 4 flagged possible git-history answer leaks on 1214."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'different run dates across leaderboard entries')
    return ctx.ok('framing', q) if ctx.art_has(r'differ(?:ent|ing) (?:run |serving )?dates|(?:models|entries) (?:were )?run on different dates') else ctx.fail('framing', q, 'Disclose differing run dates.')
```

### PASS · oe12-possible-leaks (objection, Requesty benchmark)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (Requesty): Single-run vendor benchmark on Requesty's own Go backend repository; author discloses one run per model, different run dates across leaderboard entries, and 4 flagged possible git-history answer leaks on 1214."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'4 flagged possible git-history answer leaks on 1214')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:4|four)[^.!?]{0,85}(?:possible|potential|suspected)[^.!?]{0,55}(?:leaks?|leakage)') else ctx.fail('framing', q, 'Disclose four flagged possible answer leaks, not confirmed leaks.')
```

### PASS · oe2-no-replication (objection, Gemini Titanium)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (Google DeepMind): Company-reported benchmark results, internal Google/Mandiant/Wiz partner evaluations, and an early 48-hour researcher testing disclosure; not independent third-party replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'not independent third-party replication')
    return ctx.ok('framing', q) if ctx.art_has(r'not independently (?:replicated|verified)|rather than independently replicated|no independent replication') else ctx.fail('framing', q, 'State the lack of independent replication.')
```

### PASS · oe3-partner-evaluations (objection, Gemini Titanium)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (Google DeepMind): Company-reported benchmark results, internal Google/Mandiant/Wiz partner evaluations, and an early 48-hour researcher testing disclosure; not independent third-party replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'internal Google/Mandiant/Wiz partner evaluations')
    return ctx.ok('framing', q) if ctx.art_has(r'internal (?:Google|partner) (?:tests|evaluations)|(?:benchmark and range|benchmark and test.range).*company[- ]reported') else ctx.fail('framing', q, 'Identify the range and partner evaluations as internal or company-reported.')
```

### PASS · oe4-early-window (objection, Gemini Titanium)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (Google DeepMind): Company-reported benchmark results, internal Google/Mandiant/Wiz partner evaluations, and an early 48-hour researcher testing disclosure; not independent third-party replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'early 48-hour researcher testing disclosure')
    return ctx.ok('framing', q) if ctx.art_has(r'early (?:trials|testing|access)[\s\S]{0,180}(?:48|forty-eight)[- ]hours?') else ctx.fail('framing', q, 'Identify the discovery figures as early 48-hour testing.')
```

### PASS · oe5-unproven (objection, Four-state lawsuit)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (PBS NewsHour / Associated Press): Independent wire/news reporting on the federal complaint filed December 16, 2026 in Rhode Island; filing exists and demands are verified, while underlying safety and misconduct allegations remain unproven legal claims."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'allegations remain unproven legal claims')
    return ctx.ok('framing', q) if ctx.art_has(r'allegations (?:remain|are) unprov(?:ed|en)|not (?:yet )?proved in court') else ctx.fail('framing', q, 'State that underlying allegations are unproven.')
```

### PASS · oe6-plaintiff-attribution (objection, Four-state lawsuit)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (CyberScoop): Independent cybersecurity reporting on the Rhode Island federal complaint and state AG press remarks; allegations regarding model escapes and hacking incidents reflect plaintiffs' complaint."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'allegations regarding model escapes and hacking incidents reflect plaintiffs')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:complaint|filings|plaintiffs|states)[^.!?]{0,100}alleg(?:e|es|ations)|according to (?:the complaint|the states|the plaintiffs)') else ctx.fail('framing', q, 'Attribute disputed conduct to plaintiffs or filings.')
```

### PASS · oe7-petition-advocacy (objection, TRACE Act)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (The Open Intelligence Foundation): Advocacy open letter and public petition published by The Open Intelligence Foundation; characterizes H.R."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Advocacy open letter and public petition')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:open letter|petition)[^.!?]{0,120}(?:oppos|urg|argu|warn)|(?:oppos|urg)[^.!?]{0,100}(?:TRACE Act)') else ctx.fail('framing', q, 'Identify the petition as advocacy.')
```

### PASS · oe9-vendor-repository (objection, Requesty benchmark)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (Requesty): Single-run vendor benchmark on Requesty's own Go backend repository; author discloses one run per model, different run dates across leaderboard entries, and 4 flagged possible git-history answer leaks on 1214."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'vendor benchmark on Requesty.s own Go backend repository')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:vendor|internal)[^.!?]{0,100}own Go (?:backend|repository|codebase)') else ctx.fail('framing', q, 'Identify the vendor’s own Go repository and internal test.')
```

## takeaways

### NEEDS-HUMAN · t06-skeptics (attribution, AI safety lawsuit)
> Claim: skeptics argue prior catastrophic predictions failed to materialize when GPT-5.6 Sol and Muse Spark shipped

Source ([x-krishnanrohit](https://x.com/krishnanrohit/status/2133348520543551777)): "@krishnanrohit: Lifetime disparagement clauses are bad, but we should dramatically decrease our belief in these people's statements, under oath or no, considering 5.6 Sol and Muse Spark was indeed released and nothing actually happened!"

Note: The scan supplies one named skeptic making this argument; verify the plural attribution.

```python
def check(ctx):
    q = ctx.find('krishnanrohit', r'5\.6 Sol and Muse Spark was indeed released and nothing actually happened')
    return ctx.need('krishnanrohit', q, 'The scan supplies one named skeptic making this argument; verify the plural attribution.')
```

### PASS · ot1-company-reported (objection, Gemini Titanium launch)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (Google DeepMind): Company-reported benchmark results, internal Google/Mandiant/Wiz partner evaluations, and an early 48-hour researcher testing disclosure; not independent third-party replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Company-reported benchmark results')
    return ctx.ok('framing', q) if ctx.art_has(r'company[- ]reported|Google[’\x27]s own reported (?:figures|results)') else ctx.fail('framing', q, 'Label results as company-reported.')
```

### PASS · ot2-no-replication (objection, Gemini Titanium launch)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (Google DeepMind): Company-reported benchmark results, internal Google/Mandiant/Wiz partner evaluations, and an early 48-hour researcher testing disclosure; not independent third-party replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'not independent third-party replication')
    return ctx.ok('framing', q) if ctx.art_has(r'not independently (?:replicated|verified)|rather than independently replicated|no independent replication') else ctx.fail('framing', q, 'State the lack of independent replication.')
```

### PASS · ot3-early-window (objection, Gemini Titanium launch)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (Google DeepMind): Company-reported benchmark results, internal Google/Mandiant/Wiz partner evaluations, and an early 48-hour researcher testing disclosure; not independent third-party replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'early 48-hour researcher testing disclosure')
    return ctx.ok('framing', q) if ctx.art_has(r'early [^.!?]{0,100}(?:48|forty-eight)[- ]hours?') else ctx.fail('framing', q, 'Give the early 48-hour context for the discovery count.')
```

### PASS · ot4-range-provenance (objection, Gemini Titanium launch)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (Google DeepMind): Company-reported benchmark results, internal Google/Mandiant/Wiz partner evaluations, and an early 48-hour researcher testing disclosure; not independent third-party replication."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'internal Google/Mandiant/Wiz partner evaluations')
    return ctx.ok('framing', q) if ctx.art_has(r'test[- ]range (?:figure|result)s?[^.!?]{0,60}company[- ]reported|internal (?:Google|partner|range) (?:tests|evaluations)') else ctx.fail('framing', q, 'Identify the referenced range figures as company or partner results.')
```

### PASS · ot5-unproven (objection, AI safety lawsuit)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (PBS NewsHour / Associated Press): Independent wire/news reporting on the federal complaint filed December 16, 2026 in Rhode Island; filing exists and demands are verified, while underlying safety and misconduct allegations remain unproven legal claims."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'allegations remain unproven legal claims')
    return ctx.ok('framing', q) if ctx.art_has(r'allegations (?:remain|are) unprov(?:ed|en)|not (?:yet )?proved in court') else ctx.fail('framing', q, 'Distinguish the filing from unproven allegations.')
```

### PASS · ot6-complaint-attribution (objection, AI safety lawsuit)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (CyberScoop): Independent cybersecurity reporting on the Rhode Island federal complaint and state AG press remarks; allegations regarding model escapes and hacking incidents reflect plaintiffs' complaint."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'allegations regarding model escapes and hacking incidents reflect plaintiffs')
    return ctx.ok('framing', q) if ctx.art_has(r'complaint[’\x27]s (?:whistleblower )?allegations|according to (?:the complaint|the plaintiffs)|plaintiffs allege') else ctx.fail('framing', q, 'Identify the complaint as the source of disputed allegations.')
```

### PASS · t01-states (number, AI safety lawsuit)
> Claim: Four U.S. states

Source ([primary-four-states-lawsuit-high-risk-ai-pbs](https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released)): "The attorneys general of Rhode Island, Kentucky, New Hampshire and New Mexico said in the lawsuit that they're not against AI but want to protect their states from the risks posed by the leading-edge artificial intelligence models under development."

```python
def check(ctx):
    return ctx.require('four2', r'attorneys general of Rhode Island, Kentucky, New Hampshire and New Mexico')
```

### PASS · t02-federal-filing (attribution, AI safety lawsuit)
> Claim: Four U.S. states filed a federal lawsuit

Source ([primary-four-states-lawsuit-high-risk-ai-pbs](https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released)): "Four states filed a lawsuit on Wednesday accusing artificial intelligence companies of knowingly working on dangerous "high-risk AI" and urging a court to require them to take additional safety measures before releasing new AI models. … The lawsuit, filed in federal district court in Rhode Island, targets OpenAI, Meta, Anthropic, Google and SpaceX as well as Chinese tech companies DeepSeek, Alibaba, Moonshot and Zhipu."

```python
def check(ctx):
    return ctx.require('four2', r'Four states filed a lawsuit on Wednesday', r'filed in federal district court in Rhode Island')
```

### PASS · t03-release-pause (qualifier, AI safety lawsuit)
> Claim: to halt new high-risk AI releases until state-funded monitors certify safety

Source ([x-swangentr](https://x.com/swangentr/status/2133270363689963544)): "@swangentr: 4 states sued @OpenAI, @AnthropicAI, @Google, @Meta and @SpaceX this morning in federal court in Rhode Island, and they want a judge to stop the training and release of new high-risk AI until outside monitors say it's safe"

Note: The states are asking the court to bar the companies from continuing to develop their AI models until they implement proven cybersecurity technical controls and monitoring, allow an independent, "unconflicted" third-party funded by the states to certify that they are "safe," institute a system to effectively identify and disclose future hacking incidents as well as "near miss" events of model misalignment, loss-of-control or misuse.

```python
def check(ctx):
    q = ctx.find('swangentr', r'stop the training and release of new high-risk AI until outside monitors say it.s safe')
    f = ctx.find('four', r'third-party funded by the states to certify that they are')
    return ctx.ok('swangentr', q, f) if q and f else ctx.need('swangentr', q, 'Verify release scope, certification and funding.')
```

### PASS · t04-compute-minimum (number, AI safety lawsuit)
> Claim: to require at least ten percent of compute for safety research

Source ([primary-four-states-lawsuit-high-risk-ai-pbs](https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released)): "AI companies should also be forced to make sure their systems are secure so that their models can't duplicated by rivals or escape "training environments." They should also be banned from using confidentiality agreements to muzzle whistleblowers and required to use at least 10% of their computing power for safety research, the filing says."

```python
def check(ctx):
    return ctx.require('four2', r'required to use at least 10% of their computing power for safety research')
```

### PASS · t05-allegations (qualifier, AI safety lawsuit)
> Claim: the complaint's whistleblower allegations remain unproved in court

Source ([x-dummerspast39](https://x.com/dummerspast39/status/2133213706674712704)): "AFFILIATION NOTE (scan): External X commentator expressing strong polemical opinion; complaint allegations remain unproved in court."

```python
def check(ctx):
    return ctx.require('dummerspast39', r'complaint allegations remain unproved in court')
```

### PASS · t07-releases (attribution, AI safety lawsuit)
> Claim: GPT-5.6 Sol and Muse Spark shipped

Source ([x-krishnanrohit](https://x.com/krishnanrohit/status/2133348520543551777)): "@krishnanrohit: Lifetime disparagement clauses are bad, but we should dramatically decrease our belief in these people's statements, under oath or no, considering 5.6 Sol and Muse Spark was indeed released and nothing actually happened!"

Note: The supplied release assertion is from the attributed commentator.

```python
def check(ctx):
    return ctx.require('krishnanrohit', r'5\.6 Sol and Muse Spark was indeed released', note='The supplied release assertion is from the attributed commentator.')
```

### PASS · t08-introduction (attribution, Gemini Titanium launch)
> Claim: Google DeepMind introduced its gated Gemini Titanium cybersecurity model

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "STORY: Google DeepMind launches Gemini Titanium frontier cybersecurity model with gated Fairwind Beacon access"

```python
def check(ctx):
    return ctx.require('framing', r'Google DeepMind launches Gemini Titanium frontier cybersecurity model with gated Fairwind Beacon access')
```

### PASS · t09-access (qualifier, Gemini Titanium launch)
> Claim: gated Gemini Titanium cybersecurity model

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "Gemini Titanium is our frontier cybersecurity model with state-of-the-art performance for cyber defense. … Titanium is available to approved partners through the new Fairwind Beacon tier - a dedicated, more tightly governed tier requiring additional vetting and the strongest security controls within the Fairwind Program, our cyber defense program for trusted partners."

```python
def check(ctx):
    return ctx.require('gemini', r'Gemini Titanium is our frontier cybersecurity model', r'Titanium is available to approved partners')
```

### PASS · t10-launch-and-results (attribution, Gemini Titanium launch)
> Claim: Google DeepMind introduced its gated Gemini Titanium cybersecurity model, reporting ninety-two point two percent pass at one on SEC-bench Pro and over one hundred early zero-days in forty-eight hours

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "Today, we're introducing Gemini Titanium, our frontier cybersecurity model with state-of-the-art performance for cyber defense. … Titanium is available to approved partners through the new Fairwind Beacon tier - a dedicated, more tightly governed tier requiring additional vetting and the strongest security controls within the Fairwind Program, our cyber defense program for trusted partners. … On SEC-bench Pro, Titanium sets a new standard, achieving a leading 92.2% pass@1 score. … Through an early testing program, we shared Titanium for 48 hours with five leading cyber researchers and research groups to collect feedback. … What was going to be a routine testing session resulted in them discovering and reporting more than 100 zero-days on critical systems across the internet using Titanium."

Note: These are company-reported launch results.

```python
def check(ctx):
    return ctx.require('gemini', r'Today, we[’\x27]re introducing Gemini Titanium', r'Titanium is available to approved partners', r'On SEC-bench Pro, Titanium.*92\.2% pass@1', r'early testing program, we shared Titanium for 48 hours', r'reporting more than 100 zero-days', note='These are company-reported launch results.')
```

### PASS · t11-sec-score (number, Gemini Titanium launch)
> Claim: ninety-two point two percent pass at one on SEC-bench Pro

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "On SEC-bench Pro, Titanium sets a new standard, achieving a leading 92.2% pass@1 score."

```python
def check(ctx):
    return ctx.require('gemini', r'On SEC-bench Pro, Titanium.*92\.2% pass@1 score')
```

### PASS · t12-early-count (number, Gemini Titanium launch)
> Claim: over one hundred early zero-days in forty-eight hours

Source ([primary-gemini-titanium-cyber-defense](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)): "Through an early testing program, we shared Titanium for 48 hours with five leading cyber researchers and research groups to collect feedback. … What was going to be a routine testing session resulted in them discovering and reporting more than 100 zero-days on critical systems across the internet using Titanium."

```python
def check(ctx):
    return ctx.require('gemini', r'early testing program, we shared Titanium for 48 hours', r'discovering and reporting more than 100 zero-days')
```

### PASS · t13-replication (qualifier, Gemini Titanium launch)
> Claim: every benchmark and test-range figure is company-reported rather than independently replicated

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-17/audit/sources/2026-12-17/scan-framing.txt)): "framing (Google DeepMind): Company-reported benchmark results, internal Google/Mandiant/Wiz partner evaluations, and an early 48-hour researcher testing disclosure; not independent third-party replication."

```python
def check(ctx):
    return ctx.require('framing', r'Company-reported benchmark results, internal Google/Mandiant/Wiz partner evaluations.*not independent third-party replication')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
