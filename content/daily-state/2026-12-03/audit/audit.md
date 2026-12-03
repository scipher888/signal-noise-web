# Executable audit, Daily State of AI 2026-12-03

Each claim is tested by a deterministic Python check against snapshotted source texts and X posts. PASS = the source sentence quoted supports the claim; FAIL = the source contradicts it or a required caveat is missing; NEEDS-HUMAN = opinion or not decidable by string/number match.

| artifact | PASS | FAIL | NEEDS-HUMAN | ERROR |
|---|---|---|---|---|
| episode | 81 | 3 | 29 | 0 |
| takeaways | 21 | 2 | 0 | 0 |

## Sources
- `primary-pqc-joint-warning-and-cisa`: [Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities](https://cfl.re/49fhK3H) (sha256 b3633a417d09…)
- `x-anthropicai`: [X post by @AnthropicAI (Anthropic)](https://x.com/AnthropicAI/status/2128328091781226844) (sha256 27baa0d47cc0…)
- `x-openai`: [X post by @OpenAI (OpenAI)](https://x.com/OpenAI/status/2128337212819357795) (sha256 0159d5f05066…)
- `x-binji_x`: [X post by @binji_x (binji)](https://x.com/binji_x/status/2128367021201240171) (sha256 233f7d7be4d9…)
- `x-dwarkesh_sp`: [X post by @dwarkesh_sp (Dwarkesh Patel)](https://x.com/dwarkesh_sp/status/2128373194025537685) (sha256 bf00f245c714…)
- `x-emollick`: [X post by @emollick (Ethan Mollick)](https://x.com/emollick/status/2128372737324249281) (sha256 16a3857050ca…)
- `primary-pqc-agentic-stack-audits`: [post-quantum-pqc-audit-skill](https://github.com/0xburn/post-quantum-pqc-audit-skill) (sha256 c3962c7836e8…)
- `x-voxyz_ai`: [X post by @Voxyz_ai (Vox)](https://x.com/Voxyz_ai/status/2128375843487408461) (sha256 b4582a035e4b…)
- `x-peteyburn`: [X post by @peteyburn (petey)](https://x.com/peteyburn/status/2128379727371276513) (sha256 eaee3def66b4…)
- `scan-framing`: [Morning X-first scan: verification framing per story](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt) (sha256 5645b1ee2c59…)

## episode

### FAIL · e26-future-proofs (qualifier, Public review)
> Claim: proofs they were not going to see

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "@binji_x: So basically, Anthropic published a math result about the new internet locks everyone was told to switch to, and a news account posted that Anthropic had "cracked" encryption, which it hadn't, but 1.69 million people had already seen the word cracked, so that went well, and then the CEO of Cloudflare said he was confused by the announcements from the AI labs, that the new locks were still safe, and that more was coming out about the old locks, and then on Wednesday the NSA told everyone to move to the new locks immediately, and three US agencies said AI companies disclosed early inklings of findings that affect some of the cryptography in use today, and also said that there was no immediate and widespread threat and it was chill, but also please hurry and change everything right away, and then Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle published a joint statement, which is like the Avengers assembling, except they assembled, said two sentences, then dipped, and the first sentence said hurry and the second one said they we are helping, and then the Cloudflare CEO came back and said do not ignore this, do not underestimate it, yes we were briefed on something, yes it's a big deal, no we can't give you all the details yet, which is basically like a pilot saying "interesting development here I wish I could tell you all about it" and then hanging up, and now half the timeline says it's a nothing-burger and the other half is asking claude how to move their savings into a hash function, and a physics meme account is currently the leading public authority on Shor's algorithm, and Nic Carter posted "what da hell is going on," which is still the most accurate analysis anyone has published."

Note: Not yet does not justify ruling out later disclosure of proofs.

```python
def check(ctx):
    q = ctx.find('binji_x', r'no we can.t give you all the details yet')
    return ctx.fail('binji_x', q, 'Not yet does not justify ruling out later disclosure of proofs.') if q else ctx.need('binji_x', None, 'No publication schedule for proofs is established.')
```

### FAIL · e75-older-crypto (comparison, Vox audit prompt)
> Claim: older MD5, SHA-1, and AES-128

Source ([x-voxyz_ai](https://x.com/Voxyz_ai/status/2128375843487408461)): "Flag SHA-1 and MD5 separately as old cleanup, and AES-128 as a move to AES-256."

Note: The source labels SHA-1 and MD5 old cleanup, not AES-128.

```python
def check(ctx):
    q = ctx.find('voxyz_ai', r'Flag SHA-1 and MD5 separately as old cleanup, and AES-128 as a move to AES-256')
    return ctx.fail('voxyz_ai', q, 'The source labels SHA-1 and MD5 old cleanup, not AES-128.') if q else ctx.need('voxyz_ai', None, 'Could not verify which items were called old cleanup.')
```

### FAIL · e82-cloud-hybrid-support (qualifier, Post-quantum audit tool)
> Claim: cloud edges, S3 buckets, and managed Postgres poolers already support hybrid X25519 and ML-KEM 768 key exchange

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Even when your cloud edge, S3 bucket, CDN, and managed Postgres pooler already support hybrid X25519MLKEM768, your own outbound client runtimes (Vercel Node 22 / OpenSSL 3.0, Ubuntu 24.04 Python OpenSSL 3.0, older Electron desktop apps, older Caddy 2.6.2 reverse proxies) silently fall back to classical X25519 on every connection."

Note: The conditional example does not establish support across these service categories.

```python
def check(ctx):
    q = ctx.find('pqc2', r'Even when your cloud edge, S3 bucket, CDN, and managed Postgres pooler already support hybrid X25519MLKEM768')
    return ctx.fail('pqc2', q, 'The conditional example does not establish support across these service categories.') if q else ctx.need('pqc2', None, 'No matching service and hybrid group evidence.')
```

### NEEDS-HUMAN · e02-fierce-rivals (opinion, Industry warning)
> Claim: fierce rivals

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2128328091781226844)): "@AnthropicAI: Joint statement from Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle on transition to post-quantum cryptography:"

Note: The roster does not establish how fiercely these firms compete.

```python
def check(ctx):
    return ctx.need('anthropicai', ctx.find('anthropicai', r'Joint statement from Amazon'), 'The roster does not establish how fiercely these firms compete.')
```

### NEEDS-HUMAN · e03-rare-agreement (qualifier, Industry warning)
> Claim: Eight fierce rivals rarely agree on a single sentence

Source ([x-voxyz_ai](https://x.com/Voxyz_ai/status/2128375843487408461)): "8 companies that never agree on anything just told the whole internet to change its encryption."

Note: A rhetorical characterization does not establish historical frequency.

```python
def check(ctx):
    return ctx.need('voxyz_ai', ctx.find('voxyz_ai', r'8 companies that never agree on anything'), 'A rhetorical characterization does not establish historical frequency.')
```

### NEEDS-HUMAN · e04-publication-date (number, Industry warning)
> Claim: December 2nd

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "December 02, 2026"

Note: This is the federal release date, not timestamp evidence for the company posts.

```python
def check(ctx):
    return ctx.need('pqc', ctx.find('pqc', r'December 02, 2026'), 'This is the federal release date, not timestamp evidence for the company posts.')
```

### NEEDS-HUMAN · e104-webhook-priority (opinion, Migration priorities)
> Claim: teams should track vendors for ML-DSA rather than breaking webhooks prematurely

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Adopt ML-DSA (FIPS 204) as vendors ship it."

Note: The advice is documented, but applicability to a particular team requires judgment.

```python
def check(ctx):
    return ctx.need('pqc2', ctx.find('pqc2', r'Adopt ML-DSA \(FIPS 204\) as vendors ship it'), 'The advice is documented, but applicability to a particular team requires judgment.')
```

### NEEDS-HUMAN · e105-risk-publication-speed (comparison, Closing takeaway)
> Claim: frontier AI surfaces risks faster than labs can publish them

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "framing (CISA / NSA / ONCD): Official U.S. government joint press release from ONCD, NSA, and CISA; notes undisclosed company-reported discoveries alongside an explicit assessment of no immediate widespread threat."

Note: Nondisclosure does not establish relative discovery and publication rates or inability to publish.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'undisclosed company-reported discoveries'), 'Nondisclosure does not establish relative discovery and publication rates or inability to publish.')
```

### NEEDS-HUMAN · e106-auditing-shift (comparison, Closing takeaway)
> Claim: security shifts from waiting on public proofs to auditing every hidden fallback in your own stack

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "STORY: Developers deploy coding agents and open-source probers to audit stacks for post-quantum gaps"

Note: Examples of audit tools do not prove a general change in practice or exhaustive fallback coverage.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Developers deploy coding agents and open-source probers'), 'Examples of audit tools do not prove a general change in practice or exhaustive fallback coverage.')
```

### NEEDS-HUMAN · e107-thursday-signoff (attribution, Sign-off)
> Claim: the Daily State of AI for Thursday

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "Happy Thursday!"

Note: The greeting does not identify the show or its edition.

```python
def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'Happy Thursday!'), 'The greeting does not identify the show or its edition.')
```

### NEEDS-HUMAN · e108-return-tomorrow (attribution, Sign-off)
> Claim: we will be back tomorrow

Note: No show schedule or production commitment is in the sources.

```python
def check(ctx):
    return ctx.need(None, None, 'No show schedule or production commitment is in the sources.')
```

### NEEDS-HUMAN · e14-edition-identity (attribution, Edition date)
> Claim: the Daily State of AI for Thursday, December 3rd, 2026

Note: The scan is not an edition masthead or publication record.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Morning X-first scan'), 'The scan is not an edition masthead or publication record.')
```

### NEEDS-HUMAN · e15-edition-date (number, Edition date)
> Claim: Thursday, December 3rd, 2026

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "Happy Thursday!"

Note: A weekday greeting does not establish the edition date.

```python
def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'Happy Thursday!'), 'A weekday greeting does not establish the edition date.')
```

### NEEDS-HUMAN · e17-trust-causality (opinion, Public review)
> Claim: internet encryption earned trust because anyone on earth could try to break the math in public

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "Oh, and the only reason anyone trusts any of this math to begin with is that for 50 years the whole world was allowed to attack it all in public, and the fix is now being worked out in rooms we aren't in by companies asking us to trust them."

Note: This causal explanation is commentary.

```python
def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'the only reason anyone trusts any of this math'), 'This causal explanation is commentary.')
```

### NEEDS-HUMAN · e19-workflow-inversion (comparison, Public review)
> Claim: This week inverted that workflow.

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "Oh, and the only reason anyone trusts any of this math to begin with is that for 50 years the whole world was allowed to attack it all in public, and the fix is now being worked out in rooms we aren't in by companies asking us to trust them."

Note: The source contrasts public scrutiny and private coordination; an industry-wide workflow inversion is interpretive.

```python
def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'the fix is now being worked out in rooms we aren.t in'), 'The source contrasts public scrutiny and private coordination; an industry-wide workflow inversion is interpretive.')
```

### NEEDS-HUMAN · e22-undisclosed-urgent-migration (attribution, Public review)
> Claim: triggering an urgent migration call without releasing technical details publicly

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "However, with the rapid evolution of SI and the tremendous capabilities being developed, it is incumbent upon industry and the government to work together to expeditiously upgrade our digital infrastructure and cybersecurity capabilities, with the interests of the American people front of mind."

Note: The release cites broader SI progress as the reason for urgency; it does not isolate this disclosure as the trigger.

```python
def check(ctx):
    q = ctx.find('framing', r'notes undisclosed company-reported discoveries')
    u = ctx.find('pqc', r'with the rapid evolution of SI.*expeditiously upgrade our digital infrastructure')
    if not q or not u:
        return ctx.need('pqc', u, 'Need both the nondisclosure caveat and the agencies’ stated basis for urgency.')
    return ctx.need('pqc', u, 'The release cites broader SI progress as the reason for urgency; it does not isolate this disclosure as the trigger.')
```

### NEEDS-HUMAN · e24-within-hours (qualifier, Public review)
> Claim: Within hours

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "STORY: Developers deploy coding agents and open-source probers to audit stacks for post-quantum gaps"

Note: No timestamps establish an elapsed time in hours.

```python
def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Developers deploy coding agents'), 'No timestamps establish an elapsed time in hours.')
```

### NEEDS-HUMAN · e25-builder-motivation (attribution, Public review)
> Claim: builders stopped waiting for proofs they were not going to see and aimed coding agents straight at their own stacks to hunt down silent fallbacks

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Even when your cloud edge, S3 bucket, CDN, and managed Postgres pooler already support hybrid X25519MLKEM768, your own outbound client runtimes (Vercel Node 22 / OpenSSL 3.0, Ubuntu 24.04 Python OpenSSL 3.0, older Electron desktop apps, older Caddy 2.6.2 reverse proxies) silently fall back to classical X25519 on every connection."

Note: The tool addresses fallback; the source does not establish builders’ prior behavior or motives.

```python
def check(ctx):
    return ctx.need('pqc2', ctx.find('pqc2', r'your own outbound client runtimes.*silently fall back to classical X25519'), 'The tool addresses fallback; the source does not establish builders’ prior behavior or motives.')
```

### NEEDS-HUMAN · e27-careful-wording (opinion, Federal statement)
> Claim: The federal statement chose careful wording.

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "Our current assessment, in consultation with these technology companies, is that recent SI advances do not present an immediate and widespread threat to that cryptography."

Note: Carefulness is an editorial judgment.

```python
def check(ctx):
    return ctx.need('pqc', ctx.find('pqc', r'Our current assessment.*immediate and widespread threat'), 'Carefulness is an editorial judgment.')
```

### NEEDS-HUMAN · e37-x-confusion (opinion, Reaction on X)
> Claim: On X, that gap between urgent warning and missing evidence sparked instant confusion before settling into a sharper debate.

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "@binji_x: So basically, Anthropic published a math result about the new internet locks everyone was told to switch to, and a news account posted that Anthropic had "cracked" encryption, which it hadn't, but 1.69 million people had already seen the word cracked, so that went well, and then the CEO of Cloudflare said he was confused by the announcements from the AI labs, that the new locks were still safe, and that more was coming out about the old locks, and then on Wednesday the NSA told everyone to move to the new locks immediately, and three US agencies said AI companies disclosed early inklings of findings that affect some of the cryptography in use today, and also said that there was no immediate and widespread threat and it was chill, but also please hurry and change everything right away, and then Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle published a joint statement, which is like the Avengers assembling, except they assembled, said two sentences, then dipped, and the first sentence said hurry and the second one said they we are helping, and then the Cloudflare CEO came back and said do not ignore this, do not underestimate it, yes we were briefed on something, yes it's a big deal, no we can't give you all the details yet, which is basically like a pilot saying "interesting development here I wish I could tell you all about it" and then hanging up, and now half the timeline says it's a nothing-burger and the other half is asking claude how to move their savings into a hash function, and a physics meme account is currently the leading public authority on Shor's algorithm, and Nic Carter posted "what da hell is going on," which is still the most accurate analysis anyone has published."

Note: Timing, causation and debate quality are not established by the anecdotal account.

```python
def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'half the timeline says'), 'Timing, causation and debate quality are not established by the anecdotal account.')
```

### NEEDS-HUMAN · e40-math-paper (attribution, Reaction on X)
> Claim: Anthropic had published a math paper about the newer post-quantum algorithms

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "@binji_x: So basically, Anthropic published a math result about the new internet locks everyone was told to switch to, and a news account posted that Anthropic had "cracked" encryption, which it hadn't, but 1.69 million people had already seen the word cracked, so that went well, and then the CEO of Cloudflare said he was confused by the announcements from the AI labs, that the new locks were still safe, and that more was coming out about the old locks, and then on Wednesday the NSA told everyone to move to the new locks immediately, and three US agencies said AI companies disclosed early inklings of findings that affect some of the cryptography in use today, and also said that there was no immediate and widespread threat and it was chill, but also please hurry and change everything right away, and then Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle published a joint statement, which is like the Avengers assembling, except they assembled, said two sentences, then dipped, and the first sentence said hurry and the second one said they we are helping, and then the Cloudflare CEO came back and said do not ignore this, do not underestimate it, yes we were briefed on something, yes it's a big deal, no we can't give you all the details yet, which is basically like a pilot saying "interesting development here I wish I could tell you all about it" and then hanging up, and now half the timeline says it's a nothing-burger and the other half is asking claude how to move their savings into a hash function, and a physics meme account is currently the leading public authority on Shor's algorithm, and Nic Carter posted "what da hell is going on," which is still the most accurate analysis anyone has published."

Note: A published result is described; no paper or bibliographic record is supplied.

```python
def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'Anthropic published a math result about the new internet locks'), 'A published result is described; no paper or bibliographic record is supplied.')
```

### NEEDS-HUMAN · e44-view-count (number, Reaction on X)
> Claim: drew nearly one point seven million views

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "@binji_x: So basically, Anthropic published a math result about the new internet locks everyone was told to switch to, and a news account posted that Anthropic had "cracked" encryption, which it hadn't, but 1.69 million people had already seen the word cracked, so that went well, and then the CEO of Cloudflare said he was confused by the announcements from the AI labs, that the new locks were still safe, and that more was coming out about the old locks, and then on Wednesday the NSA told everyone to move to the new locks immediately, and three US agencies said AI companies disclosed early inklings of findings that affect some of the cryptography in use today, and also said that there was no immediate and widespread threat and it was chill, but also please hurry and change everything right away, and then Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle published a joint statement, which is like the Avengers assembling, except they assembled, said two sentences, then dipped, and the first sentence said hurry and the second one said they we are helping, and then the Cloudflare CEO came back and said do not ignore this, do not underestimate it, yes we were briefed on something, yes it's a big deal, no we can't give you all the details yet, which is basically like a pilot saying "interesting development here I wish I could tell you all about it" and then hanging up, and now half the timeline says it's a nothing-burger and the other half is asking claude how to move their savings into a hash function, and a physics meme account is currently the leading public authority on Shor's algorithm, and Nic Carter posted "what da hell is going on," which is still the most accurate analysis anyone has published."

Note: The number is consistent, but people who saw the word are not explicitly a platform view count.

```python
def check(ctx):
    q = ctx.find('binji_x', r'\d+(?:\.\d+)? million people had already seen the word cracked')
    if not q:
        return ctx.need('binji_x', None, 'No matching audience figure.')
    n = float(re.search(r'(\d+(?:\.\d+)?) million people', q, re.I).group(1))
    if not 1.65 <= n < 1.7:
        return ctx.fail('binji_x', q, 'The cited audience does not round up to 1.7 million.')
    return ctx.need('binji_x', q, 'The number is consistent, but people who saw the word are not explicitly a platform view count.')
```

### NEEDS-HUMAN · e46-bewildered-tone (opinion, Reaction on X)
> Claim: Cloudflare's CEO initially sounded bewildered

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "@binji_x: So basically, Anthropic published a math result about the new internet locks everyone was told to switch to, and a news account posted that Anthropic had "cracked" encryption, which it hadn't, but 1.69 million people had already seen the word cracked, so that went well, and then the CEO of Cloudflare said he was confused by the announcements from the AI labs, that the new locks were still safe, and that more was coming out about the old locks, and then on Wednesday the NSA told everyone to move to the new locks immediately, and three US agencies said AI companies disclosed early inklings of findings that affect some of the cryptography in use today, and also said that there was no immediate and widespread threat and it was chill, but also please hurry and change everything right away, and then Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle published a joint statement, which is like the Avengers assembling, except they assembled, said two sentences, then dipped, and the first sentence said hurry and the second one said they we are helping, and then the Cloudflare CEO came back and said do not ignore this, do not underestimate it, yes we were briefed on something, yes it's a big deal, no we can't give you all the details yet, which is basically like a pilot saying "interesting development here I wish I could tell you all about it" and then hanging up, and now half the timeline says it's a nothing-burger and the other half is asking claude how to move their savings into a hash function, and a physics meme account is currently the leading public authority on Shor's algorithm, and Nic Carter posted "what da hell is going on," which is still the most accurate analysis anyone has published."

Note: The account reports confusion; how he sounded is a tone judgment.

```python
def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'CEO of Cloudflare said he was confused'), 'The account reports confusion; how he sounded is a tone judgment.')
```

### NEEDS-HUMAN · e47-private-briefing (qualifier, Reaction on X)
> Claim: After a private briefing

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "@binji_x: So basically, Anthropic published a math result about the new internet locks everyone was told to switch to, and a news account posted that Anthropic had "cracked" encryption, which it hadn't, but 1.69 million people had already seen the word cracked, so that went well, and then the CEO of Cloudflare said he was confused by the announcements from the AI labs, that the new locks were still safe, and that more was coming out about the old locks, and then on Wednesday the NSA told everyone to move to the new locks immediately, and three US agencies said AI companies disclosed early inklings of findings that affect some of the cryptography in use today, and also said that there was no immediate and widespread threat and it was chill, but also please hurry and change everything right away, and then Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle published a joint statement, which is like the Avengers assembling, except they assembled, said two sentences, then dipped, and the first sentence said hurry and the second one said they we are helping, and then the Cloudflare CEO came back and said do not ignore this, do not underestimate it, yes we were briefed on something, yes it's a big deal, no we can't give you all the details yet, which is basically like a pilot saying "interesting development here I wish I could tell you all about it" and then hanging up, and now half the timeline says it's a nothing-burger and the other half is asking claude how to move their savings into a hash function, and a physics meme account is currently the leading public authority on Shor's algorithm, and Nic Carter posted "what da hell is going on," which is still the most accurate analysis anyone has published."

Note: A prior briefing is reported, but the briefing itself is not explicitly identified as private.

```python
def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'CEO came back.*yes we were briefed on something.*can.t give you all the details yet'), 'A prior briefing is reported, but the briefing itself is not explicitly identified as private.')
```

### NEEDS-HUMAN · e48-sober-reversal (opinion, Reaction on X)
> Claim: Cloudflare's chief came back with a sober reversal

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "@binji_x: So basically, Anthropic published a math result about the new internet locks everyone was told to switch to, and a news account posted that Anthropic had "cracked" encryption, which it hadn't, but 1.69 million people had already seen the word cracked, so that went well, and then the CEO of Cloudflare said he was confused by the announcements from the AI labs, that the new locks were still safe, and that more was coming out about the old locks, and then on Wednesday the NSA told everyone to move to the new locks immediately, and three US agencies said AI companies disclosed early inklings of findings that affect some of the cryptography in use today, and also said that there was no immediate and widespread threat and it was chill, but also please hurry and change everything right away, and then Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle published a joint statement, which is like the Avengers assembling, except they assembled, said two sentences, then dipped, and the first sentence said hurry and the second one said they we are helping, and then the Cloudflare CEO came back and said do not ignore this, do not underestimate it, yes we were briefed on something, yes it's a big deal, no we can't give you all the details yet, which is basically like a pilot saying "interesting development here I wish I could tell you all about it" and then hanging up, and now half the timeline says it's a nothing-burger and the other half is asking claude how to move their savings into a hash function, and a physics meme account is currently the leading public authority on Shor's algorithm, and Nic Carter posted "what da hell is going on," which is still the most accurate analysis anyone has published."

Note: Whether the later statement was sober or a reversal requires interpretation.

```python
def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'CEO came back and said do not ignore this'), 'Whether the later statement was sober or a reversal requires interpretation.')
```

### NEEDS-HUMAN · e49-ceo-warning (attribution, Reaction on X)
> Claim: Cloudflare's chief came back with a sober reversal, warning engineers not to ignore or underestimate the news while confirming he could not share details yet

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "@binji_x: So basically, Anthropic published a math result about the new internet locks everyone was told to switch to, and a news account posted that Anthropic had "cracked" encryption, which it hadn't, but 1.69 million people had already seen the word cracked, so that went well, and then the CEO of Cloudflare said he was confused by the announcements from the AI labs, that the new locks were still safe, and that more was coming out about the old locks, and then on Wednesday the NSA told everyone to move to the new locks immediately, and three US agencies said AI companies disclosed early inklings of findings that affect some of the cryptography in use today, and also said that there was no immediate and widespread threat and it was chill, but also please hurry and change everything right away, and then Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle published a joint statement, which is like the Avengers assembling, except they assembled, said two sentences, then dipped, and the first sentence said hurry and the second one said they we are helping, and then the Cloudflare CEO came back and said do not ignore this, do not underestimate it, yes we were briefed on something, yes it's a big deal, no we can't give you all the details yet, which is basically like a pilot saying "interesting development here I wish I could tell you all about it" and then hanging up, and now half the timeline says it's a nothing-burger and the other half is asking claude how to move their savings into a hash function, and a physics meme account is currently the leading public authority on Shor's algorithm, and Nic Carter posted "what da hell is going on," which is still the most accurate analysis anyone has published."

Note: The warning and limits on disclosure are reported; an engineers-only audience and the characterization as a reversal are not established.

```python
def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'Cloudflare CEO came back and said do not ignore this, do not underestimate it.*we can.t give you all the details yet'), 'The warning and limits on disclosure are reported; an engineers-only audience and the characterization as a reversal are not established.')
```

### NEEDS-HUMAN · e53-commentator-contrast (comparison, Capability debate)
> Claim: Commentators split over what that closed-door warning signals.

Source ([x-dwarkesh_sp](https://x.com/dwarkesh_sp/status/2128373194025537685)): "But we should just avoid ever being put in such a situation."

Note: Different emphases do not by themselves establish disagreement over the warning’s meaning.

```python
def check(ctx):
    return ctx.need('dwarkesh_sp', ctx.find('dwarkesh_sp', r'avoid ever being put in such a situation'), 'Different emphases do not by themselves establish disagreement over the warning’s meaning.')
```

### NEEDS-HUMAN · e64-calmer-view (comparison, Capability debate)
> Claim: took the calmer view

Source ([x-emollick](https://x.com/emollick/status/2128372737324249281)): "@emollick: The AI cyber situation has been more orderly than the nightmare scenarios."

Note: Relative calm is an editorial comparison, not a source fact.

```python
def check(ctx):
    return ctx.need('emollick', ctx.find('emollick', r'more orderly than the nightmare scenarios'), 'Relative calm is an editorial comparison, not a source fact.')
```

### NEEDS-HUMAN · e68-practical-response (opinion, Vox audit prompt)
> Claim: the response was immediate and practical

Source ([x-voxyz_ai](https://x.com/Voxyz_ai/status/2128375843487408461)): "Paste this into Claude Code:"

Note: Practicality is subjective and the excerpt does not establish elapsed time.

```python
def check(ctx):
    return ctx.need('voxyz_ai', ctx.find('voxyz_ai', r'Paste this into Claude Code'), 'Practicality is subjective and the excerpt does not establish elapsed time.')
```

### NEEDS-HUMAN · e80-warning-value (opinion, Post-quantum audit tool)
> Claim: Its central technical warning cuts straight through the guesswork

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "The #1 trap engineers miss: TLS is a two-sided handshake."

Note: How much guesswork the warning removes is subjective.

```python
def check(ctx):
    return ctx.need('pqc2', ctx.find('pqc2', r'The #1 trap engineers miss'), 'How much guesswork the warning removes is subjective.')
```

### NEEDS-HUMAN · e98-priority-value (opinion, Migration priorities)
> Claim: The same audit framework separates real urgency from wasted effort.

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Urgent Today"

Note: The framework gives priorities; calling other work wasted is evaluative.

```python
def check(ctx):
    return ctx.need('pqc2', ctx.find('pqc2', r'Urgent Today'), 'The framework gives priorities; calling other work wasted is evaluative.')
```

### NEEDS-HUMAN · e99-upgrade-today (opinion, Migration priorities)
> Claim: TLS and SSH key exchange need upgrades today because traffic recorded now can be decrypted later.

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Harvest Now, Decrypt Later (HNDL): Traffic recorded today can be decrypted later by a quantum computer."

Note: The README recommends urgency; whether upgrades are needed today depends on exposure and data lifetime.

```python
def check(ctx):
    return ctx.need('pqc2', ctx.find('pqc2', r'Traffic recorded today can be decrypted later by a quantum computer'), 'The README recommends urgency; whether upgrades are needed today depends on exposure and data lifetime.')
```

### PASS · e01-eight-signatories (number, Industry warning)
> Claim: Eight fierce rivals

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2128328091781226844)): "@AnthropicAI: Joint statement from Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle on transition to post-quantum cryptography:"

Note: Eight signatories; fierceness is assessed separately.

```python
def check(ctx):
    q = ctx.find('anthropicai', r'Joint statement from ([^:]+?) on transition')
    if not q:
        return ctx.need('anthropicai', None, 'No signatory roster found.')
    roster = re.search(r'Joint statement from ([^:]+?) on transition', q, re.I).group(1)
    n = len(re.split(r',\s*(?:and\s+)?|\s+and\s+', roster))
    return ctx.ok('anthropicai', q, 'Eight signatories; fierceness is assessed separately.') if n == 8 else ctx.fail('anthropicai', q, 'Signatory count is not eight.')
```

### PASS · e05-matching-publishers (attribution, Industry warning)
> Claim: Anthropic and OpenAI published the exact same two sentences

Source ([x-openai](https://x.com/OpenAI/status/2128337212819357795)): "We strongly support the guidance issued by the U.S. government urging organizations to move to the algorithms in the National Institute of Standards and Technology (NIST) Post-Quantum Cryptography (PQC) standards and to accelerate the migration as soon as possible.
We are working to support organizations and governments in implementing this change across the internet."

Note: Both sentences match the Anthropic post verbatim.

```python
def check(ctx):
    pairs = [(a, ctx.find(a, r'We strongly support the guidance issued by the U\.S\. government'), ctx.find(a, r'We are working to support organizations and governments')) for a in ('anthropicai', 'openai')]
    if any(not x or not y for a, x, y in pairs):
        return ctx.need('framing', ctx.find('framing', r'published identically by Anthropic and OpenAI'), 'Could not retrieve both sentences from each post.')
    if any(pairs[0][i].strip() != pairs[1][i].strip() for i in (1, 2)):
        return ctx.fail('openai', pairs[1][1] + '\n' + pairs[1][2], 'The two statement bodies differ.')
    return ctx.ok('openai', pairs[1][1] + '\n' + pairs[1][2], 'Both sentences match the Anthropic post verbatim.')
```

### PASS · e06-exact-text (comparison, Industry warning)
> Claim: the exact same two sentences

Source ([x-openai](https://x.com/OpenAI/status/2128337212819357795)): "We strongly support the guidance issued by the U.S. government urging organizations to move to the algorithms in the National Institute of Standards and Technology (NIST) Post-Quantum Cryptography (PQC) standards and to accelerate the migration as soon as possible.
We are working to support organizations and governments in implementing this change across the internet."

Note: Both sentences agree verbatim.

```python
def check(ctx):
    patterns = (r'We strongly support the guidance issued by the U\.S\. government', r'We are working to support organizations and governments')
    left = [ctx.find('anthropicai', p) for p in patterns]
    right = [ctx.find('openai', p) for p in patterns]
    if not all(left + right):
        return ctx.need('framing', ctx.find('framing', r'matching Anthropic.s publication'), 'Need the complete pair of sentences from both posts.')
    quote = '\n'.join(right)
    return ctx.ok('openai', quote, 'Both sentences agree verbatim.') if [s.strip() for s in left] == [s.strip() for s in right] else ctx.fail('openai', quote, 'At least one sentence differs from Anthropic’s.')
```

### PASS · e07-two-sentences (number, Industry warning)
> Claim: two sentences

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "@binji_x: So basically, Anthropic published a math result about the new internet locks everyone was told to switch to, and a news account posted that Anthropic had "cracked" encryption, which it hadn't, but 1.69 million people had already seen the word cracked, so that went well, and then the CEO of Cloudflare said he was confused by the announcements from the AI labs, that the new locks were still safe, and that more was coming out about the old locks, and then on Wednesday the NSA told everyone to move to the new locks immediately, and three US agencies said AI companies disclosed early inklings of findings that affect some of the cryptography in use today, and also said that there was no immediate and widespread threat and it was chill, but also please hurry and change everything right away, and then Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle published a joint statement, which is like the Avengers assembling, except they assembled, said two sentences, then dipped, and the first sentence said hurry and the second one said they we are helping, and then the Cloudflare CEO came back and said do not ignore this, do not underestimate it, yes we were briefed on something, yes it's a big deal, no we can't give you all the details yet, which is basically like a pilot saying "interesting development here I wish I could tell you all about it" and then hanging up, and now half the timeline says it's a nothing-burger and the other half is asking claude how to move their savings into a hash function, and a physics meme account is currently the leading public authority on Shor's algorithm, and Nic Carter posted "what da hell is going on," which is still the most accurate analysis anyone has published."

```python
def check(ctx):
    return ctx.support_or_contradict('binji_x', r'assembled, said two sentences, then dipped', r'assembled, said (?:one|three|four) sentences?, then dipped', 'Count refers to the statement body, not the heading or link.')
```

### PASS · e08-group-representation (attribution, Industry warning)
> Claim: on behalf of an eight-company group

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "framing (Anthropic): Official company joint statement published identically by Anthropic and OpenAI on behalf of eight technology companies."

```python
def check(ctx):
    return ctx.require('framing', r'joint statement published identically by Anthropic and OpenAI on behalf of eight technology companies')
```

### PASS · e09-group-size (number, Industry warning)
> Claim: eight-company group

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "framing (Anthropic): Official company joint statement published identically by Anthropic and OpenAI on behalf of eight technology companies."

```python
def check(ctx):
    return ctx.support_or_contradict('framing', r'on behalf of eight technology companies', r'on behalf of (?:seven|nine|ten) technology companies', 'Count the companies represented by the statement.')
```

### PASS · e10-other-signatories (attribution, Industry warning)
> Claim: alongside Amazon, Apple, Cloudflare, Google, Microsoft, and Oracle

Source ([x-openai](https://x.com/OpenAI/status/2128337212819357795)): "@OpenAI: Joint statement from Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle on transition to post-quantum cryptography:"

```python
def check(ctx):
    return ctx.require('openai', r'Joint statement from Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle')
```

### PASS · e100-record-now-decrypt-later (qualifier, Migration priorities)
> Claim: traffic recorded now can be decrypted later

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Harvest Now, Decrypt Later (HNDL): Traffic recorded today can be decrypted later by a quantum computer."

Note: Applies to the vulnerable key exchanges discussed, not all recorded traffic.

```python
def check(ctx):
    return ctx.require('pqc2', r'Traffic recorded today can be decrypted later by a quantum computer', note='Applies to the vulnerable key exchanges discussed, not all recorded traffic.')
```

### PASS · e101-symmetric-and-hash (qualifier, Migration priorities)
> Claim: Symmetric encryption like AES-256 and SHA-256 hashing are already quantum-safe

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Symmetric Encryption & Hashes (AES-256-GCM, ChaCha20-Poly1305, HMAC-SHA256, SHA-256/512, HKDF) … Already Quantum-Safe"

Note: The README uses quantum-safe as a posture label, not a guarantee against every attack.

```python
def check(ctx):
    return ctx.require('pqc2', r'Symmetric Encryption & Hashes \(AES-256-GCM, ChaCha20-Poly1305, HMAC-SHA256, SHA-256/512, HKDF\)', r'Already Quantum-Safe', note='The README uses quantum-safe as a posture label, not a guarantee against every attack.')
```

### PASS · e102-signature-threat (qualifier, Migration priorities)
> Claim: digital signatures like RSA and Ed25519 certificates require a live break at verification time

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Digital Signatures (RSA, ECDSA, Ed25519 certs, webhooks, signed URLs) … Requires a live quantum computer at verification time to forge (not HNDL)."

Note: This is the README’s quantum-forgery threat model, not a claim about every way signatures can fail.

```python
def check(ctx):
    return ctx.require('pqc2', r'Digital Signatures \(RSA, ECDSA, Ed25519 certs, webhooks, signed URLs\)', r'Requires a live quantum computer at verification time to forge \(not HNDL\)', note='This is the README’s quantum-forgery threat model, not a claim about every way signatures can fail.')
```

### PASS · e103-migration-contrast (comparison, Migration priorities)
> Claim: Symmetric encryption like AES-256 and SHA-256 hashing are already quantum-safe, while digital signatures like RSA and Ed25519 certificates require a live break at verification time

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Symmetric Encryption & Hashes (AES-256-GCM, ChaCha20-Poly1305, HMAC-SHA256, SHA-256/512, HKDF) … Already Quantum-Safe … Digital Signatures (RSA, ECDSA, Ed25519 certs, webhooks, signed URLs) … Requires a live quantum computer at verification time to forge (not HNDL)."

```python
def check(ctx):
    return ctx.require('pqc2', r'Symmetric Encryption & Hashes \(AES-256-GCM.*SHA-256/512', r'Already Quantum-Safe', r'Digital Signatures \(RSA, ECDSA, Ed25519 certs', r'Requires a live quantum computer at verification time to forge \(not HNDL\)')
```

### PASS · e11-nist-endorsement (attribution, Industry warning)
> Claim: They urged organizations to move to NIST post-quantum cryptography standards as fast as possible

Source ([x-anthropicai](https://x.com/AnthropicAI/status/2128328091781226844)): "We strongly support the guidance issued by the U.S. government urging organizations to move to the algorithms in the National Institute of Standards and Technology (NIST) Post-Quantum Cryptography (PQC) standards and to accelerate the migration as soon as possible."

Note: The companies endorsed the government’s urgent recommendation.

```python
def check(ctx):
    return ctx.require('anthropicai', r'We strongly support the guidance issued by the U\.S\. government urging organizations to move to the algorithms in the National Institute of Standards and Technology \(NIST\) Post-Quantum Cryptography \(PQC\) standards and to accelerate the migration as soon as possible', note='The companies endorsed the government’s urgent recommendation.')
```

### PASS · e12-migration-urgency (qualifier, Industry warning)
> Claim: as fast as possible

Source ([x-openai](https://x.com/OpenAI/status/2128337212819357795)): "We strongly support the guidance issued by the U.S. government urging organizations to move to the algorithms in the National Institute of Standards and Technology (NIST) Post-Quantum Cryptography (PQC) standards and to accelerate the migration as soon as possible."

```python
def check(ctx):
    return ctx.require('openai', r'accelerate the migration as soon as possible')
```

### PASS · e13-joint-agencies (attribution, Industry warning)
> Claim: a joint warning from the NSA, CISA, and the Office of the National Cyber Director

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "framing (CISA / NSA / ONCD): Official U.S. government joint press release from ONCD, NSA, and CISA; notes undisclosed company-reported discoveries alongside an explicit assessment of no immediate widespread threat."

```python
def check(ctx):
    return ctx.require('framing', r'Official U\.S\. government joint press release from ONCD, NSA, and CISA')
```

### PASS · e16-fifty-years (number, Public review)
> Claim: For fifty years

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "Oh, and the only reason anyone trusts any of this math to begin with is that for 50 years the whole world was allowed to attack it all in public, and the fix is now being worked out in rooms we aren't in by companies asking us to trust them."

```python
def check(ctx):
    return ctx.support_or_contradict('binji_x', r'for 50 years the whole world was allowed to attack it all in public', r'for (?:40|60) years the whole world was allowed to attack it all in public', 'This is binji’s historical characterization, not an independent chronology.')
```

### PASS · e18-public-scrutiny (qualifier, Public review)
> Claim: anyone on earth could try to break the math in public

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "Oh, and the only reason anyone trusts any of this math to begin with is that for 50 years the whole world was allowed to attack it all in public, and the fix is now being worked out in rooms we aren't in by companies asking us to trust them."

Note: Supports this description as binji’s characterization.

```python
def check(ctx):
    return ctx.require('binji_x', r'the whole world was allowed to attack it all in public', note='Supports this description as binji’s characterization.')
```

### PASS · e20-disclosures-to-agencies (attribution, Public review)
> Claim: American AI companies disclosed mathematical findings to federal cyber agencies affecting some cryptography in use today

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "The latest generation of SI models-so-called "frontier" models-developed by U.S. companies has demonstrated the capability to solve some of the most complex and previously unsolved problems in the field of mathematics. … Recently, American SI companies have disclosed discoveries that impact the security of some cryptography currently in use. … Our current assessment, in consultation with these technology companies, is that recent SI advances do not present an immediate and widespread threat to that cryptography."

Note: The disclosure is reported in the joint agencies’ account of their consultation with the companies.

```python
def check(ctx):
    return ctx.require('pqc', r'latest generation of SI models.*previously unsolved problems in the field of mathematics', r'American SI companies have disclosed discoveries that impact the security of some cryptography currently in use', r'Our current assessment, in consultation with these technology companies', note='The disclosure is reported in the joint agencies’ account of their consultation with the companies.')
```

### PASS · e21-current-cryptography (qualifier, Public review)
> Claim: some cryptography in use today

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "Recently, American SI companies have disclosed discoveries that impact the security of some cryptography currently in use."

```python
def check(ctx):
    return ctx.require('pqc', r'disclosed discoveries that impact the security of some cryptography currently in use')
```

### PASS · e23-no-public-details (qualifier, Public review)
> Claim: without releasing technical details publicly

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "framing (CISA / NSA / ONCD): Official U.S. government joint press release from ONCD, NSA, and CISA; notes undisclosed company-reported discoveries alongside an explicit assessment of no immediate widespread threat."

```python
def check(ctx):
    return ctx.require('framing', r'notes undisclosed company-reported discoveries')
```

### PASS · e28-frontier-math (attribution, Federal statement)
> Claim: Agencies reported that frontier Super Intelligence models solved complex previously unsolved math problems

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "The latest generation of SI models-so-called "frontier" models-developed by U.S. companies has demonstrated the capability to solve some of the most complex and previously unsolved problems in the field of mathematics."

```python
def check(ctx):
    return ctx.require('pqc', r'latest generation of SI models.*frontier.*demonstrated the capability to solve some of the most complex and previously unsolved problems in the field of mathematics')
```

### PASS · e29-unsolved-problems (qualifier, Federal statement)
> Claim: complex previously unsolved math problems

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "The latest generation of SI models-so-called "frontier" models-developed by U.S. companies has demonstrated the capability to solve some of the most complex and previously unsolved problems in the field of mathematics."

```python
def check(ctx):
    return ctx.require('pqc', r'some of the most complex and previously unsolved problems in the field of mathematics')
```

### PASS · e30-security-discoveries (attribution, Federal statement)
> Claim: U.S. companies disclosed discoveries with real implications for current digital security

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "Recently, American SI companies have disclosed discoveries that impact the security of some cryptography currently in use."

```python
def check(ctx):
    return ctx.require('pqc', r'American SI companies have disclosed discoveries that impact the security of some cryptography currently in use')
```

### PASS · e31-real-implications (qualifier, Federal statement)
> Claim: with real implications for current digital security

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "These problem-solving capabilities have real implications for the digital security systems-often referred to as "cryptographic" systems-that secure our communications systems and other digital infrastructure. … Recently, American SI companies have disclosed discoveries that impact the security of some cryptography currently in use."

```python
def check(ctx):
    return ctx.require('pqc', r'have real implications for the digital security systems', r'impact the security of some cryptography currently in use')
```

### PASS · e32-assessment-and-upgrades (attribution, Federal statement)
> Claim: CISA, the NSA, and the White House cyber office stressed there is no immediate and widespread threat, yet called for rapid upgrades across critical infrastructure

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "Our current assessment, in consultation with these technology companies, is that recent SI advances do not present an immediate and widespread threat to that cryptography. … However, with the rapid evolution of SI and the tremendous capabilities being developed, it is incumbent upon industry and the government to work together to expeditiously upgrade our digital infrastructure and cybersecurity capabilities, with the interests of the American people front of mind. … These efforts include ensuring that America's critical infrastructure providers have the necessary information and capabilities to upgrade and secure their systems in this evolving environment."

```python
def check(ctx):
    if ctx.absent('framing', r'joint press release from ONCD, NSA, and CISA'):
        return ctx.need('framing', None, 'Joint attribution not established.')
    return ctx.require('pqc', r'Our current assessment.*do not present an immediate and widespread threat to that cryptography', r'expeditiously upgrade our digital infrastructure and cybersecurity capabilities', r'critical infrastructure providers have the necessary information and capabilities to upgrade and secure their systems')
```

### PASS · e33-threat-assessment (qualifier, Federal statement)
> Claim: no immediate and widespread threat

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "Our current assessment, in consultation with these technology companies, is that recent SI advances do not present an immediate and widespread threat to that cryptography."

```python
def check(ctx):
    return ctx.support_or_contradict('pqc', r'do not present an immediate and widespread threat to that cryptography', r'recent SI advances (?:do present|present) an immediate and widespread threat', 'The assessment is about the cryptography discussed, not a general guarantee.')
```

### PASS · e34-critical-upgrades (qualifier, Federal statement)
> Claim: rapid upgrades across critical infrastructure

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "However, with the rapid evolution of SI and the tremendous capabilities being developed, it is incumbent upon industry and the government to work together to expeditiously upgrade our digital infrastructure and cybersecurity capabilities, with the interests of the American people front of mind. … These efforts include ensuring that America's critical infrastructure providers have the necessary information and capabilities to upgrade and secure their systems in this evolving environment."

```python
def check(ctx):
    return ctx.require('pqc', r'expeditiously upgrade our digital infrastructure and cybersecurity capabilities', r'critical infrastructure providers have the necessary information and capabilities to upgrade and secure their systems')
```

### PASS · e35-building-on-order (attribution, Federal statement)
> Claim: building on June's Executive Order 14412

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "In June, President Trump signed Executive Order 14412 ("Securing the Nation Against Advanced Cryptographic Attacks") to accelerate the nation's transition to a post-quantum cryptography readiness posture. … As SI capabilities have advanced, the Administration has further accelerated this effort to strengthen cryptographic protections through a coordinated, whole-of-government and whole-of-industry approach."

```python
def check(ctx):
    return ctx.require('pqc', r'In June, President Trump signed Executive Order 14412\b.*to accelerate', r'the Administration has further accelerated this effort')
```

### PASS · e36-order-number (number, Federal statement)
> Claim: June's Executive Order 14412

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "In June, President Trump signed Executive Order 14412 ("Securing the Nation Against Advanced Cryptographic Attacks") to accelerate the nation's transition to a post-quantum cryptography readiness posture."

```python
def check(ctx):
    q = ctx.find('pqc', r'In \w+, President Trump signed Executive Order \d+')
    if not q:
        return ctx.need('pqc', None, 'No signing month and order number found.')
    return ctx.ok('pqc', q) if re.search(r'In June, President Trump signed Executive Order 14412\b', q, re.I) else ctx.fail('pqc', q, 'Signing month or order number differs.')
```

### PASS · e38-warning-evidence-gap (comparison, Reaction on X)
> Claim: gap between urgent warning and missing evidence

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "@binji_x: So basically, Anthropic published a math result about the new internet locks everyone was told to switch to, and a news account posted that Anthropic had "cracked" encryption, which it hadn't, but 1.69 million people had already seen the word cracked, so that went well, and then the CEO of Cloudflare said he was confused by the announcements from the AI labs, that the new locks were still safe, and that more was coming out about the old locks, and then on Wednesday the NSA told everyone to move to the new locks immediately, and three US agencies said AI companies disclosed early inklings of findings that affect some of the cryptography in use today, and also said that there was no immediate and widespread threat and it was chill, but also please hurry and change everything right away, and then Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle published a joint statement, which is like the Avengers assembling, except they assembled, said two sentences, then dipped, and the first sentence said hurry and the second one said they we are helping, and then the Cloudflare CEO came back and said do not ignore this, do not underestimate it, yes we were briefed on something, yes it's a big deal, no we can't give you all the details yet, which is basically like a pilot saying "interesting development here I wish I could tell you all about it" and then hanging up, and now half the timeline says it's a nothing-burger and the other half is asking claude how to move their savings into a hash function, and a physics meme account is currently the leading public authority on Shor's algorithm, and Nic Carter posted "what da hell is going on," which is still the most accurate analysis anyone has published. … Nobody has shown a working attack, and no break is public, and holding back the details until people can change their locks is the correct thing to do, but the public communication strategy so far has been eight companies, three government agencies and a tech ceo collectively telling us that we should know something without telling us the thing we should know."

Note: The evidence gap is public, not a claim that no evidence exists.

```python
def check(ctx):
    return ctx.require('binji_x', r'told everyone to move to the new locks immediately', r'Nobody has shown a working attack, and no break is public', note='The evidence gap is public, not a claim that no evidence exists.')
```

### PASS · e39-binji-timeline (attribution, Reaction on X)
> Claim: Commentator binji walked through the timeline

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "@binji_x: So basically, Anthropic published a math result about the new internet locks everyone was told to switch to, and a news account posted that Anthropic had "cracked" encryption, which it hadn't, but 1.69 million people had already seen the word cracked, so that went well, and then the CEO of Cloudflare said he was confused by the announcements from the AI labs, that the new locks were still safe, and that more was coming out about the old locks, and then on Wednesday the NSA told everyone to move to the new locks immediately, and three US agencies said AI companies disclosed early inklings of findings that affect some of the cryptography in use today, and also said that there was no immediate and widespread threat and it was chill, but also please hurry and change everything right away, and then Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle published a joint statement, which is like the Avengers assembling, except they assembled, said two sentences, then dipped, and the first sentence said hurry and the second one said they we are helping, and then the Cloudflare CEO came back and said do not ignore this, do not underestimate it, yes we were briefed on something, yes it's a big deal, no we can't give you all the details yet, which is basically like a pilot saying "interesting development here I wish I could tell you all about it" and then hanging up, and now half the timeline says it's a nothing-burger and the other half is asking claude how to move their savings into a hash function, and a physics meme account is currently the leading public authority on Shor's algorithm, and Nic Carter posted "what da hell is going on," which is still the most accurate analysis anyone has published. … AFFILIATION NOTE (scan): Independent commentator; not affiliated with the signatory companies or agencies."

```python
def check(ctx):
    return ctx.require('binji_x', r'Anthropic published a math result.*and then on Wednesday.*and then the Cloudflare CEO came back', r'Independent commentator')
```

### PASS · e41-new-algorithms (comparison, Reaction on X)
> Claim: the newer post-quantum algorithms

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "@binji_x: So basically, Anthropic published a math result about the new internet locks everyone was told to switch to, and a news account posted that Anthropic had "cracked" encryption, which it hadn't, but 1.69 million people had already seen the word cracked, so that went well, and then the CEO of Cloudflare said he was confused by the announcements from the AI labs, that the new locks were still safe, and that more was coming out about the old locks, and then on Wednesday the NSA told everyone to move to the new locks immediately, and three US agencies said AI companies disclosed early inklings of findings that affect some of the cryptography in use today, and also said that there was no immediate and widespread threat and it was chill, but also please hurry and change everything right away, and then Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle published a joint statement, which is like the Avengers assembling, except they assembled, said two sentences, then dipped, and the first sentence said hurry and the second one said they we are helping, and then the Cloudflare CEO came back and said do not ignore this, do not underestimate it, yes we were briefed on something, yes it's a big deal, no we can't give you all the details yet, which is basically like a pilot saying "interesting development here I wish I could tell you all about it" and then hanging up, and now half the timeline says it's a nothing-burger and the other half is asking claude how to move their savings into a hash function, and a physics meme account is currently the leading public authority on Shor's algorithm, and Nic Carter posted "what da hell is going on," which is still the most accurate analysis anyone has published."

```python
def check(ctx):
    if ctx.absent('openai', r'move to the algorithms in the National Institute of Standards and Technology \(NIST\) Post-Quantum Cryptography'):
        return ctx.need('openai', None, 'No link between the migration target and post-quantum standards.')
    return ctx.require('binji_x', r'the new internet locks everyone was told to switch to.*the new locks were still safe.*the old locks')
```

### PASS · e42-news-account (attribution, Reaction on X)
> Claim: a news account falsely claimed Anthropic had cracked encryption

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "@binji_x: So basically, Anthropic published a math result about the new internet locks everyone was told to switch to, and a news account posted that Anthropic had "cracked" encryption, which it hadn't, but 1.69 million people had already seen the word cracked, so that went well, and then the CEO of Cloudflare said he was confused by the announcements from the AI labs, that the new locks were still safe, and that more was coming out about the old locks, and then on Wednesday the NSA told everyone to move to the new locks immediately, and three US agencies said AI companies disclosed early inklings of findings that affect some of the cryptography in use today, and also said that there was no immediate and widespread threat and it was chill, but also please hurry and change everything right away, and then Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle published a joint statement, which is like the Avengers assembling, except they assembled, said two sentences, then dipped, and the first sentence said hurry and the second one said they we are helping, and then the Cloudflare CEO came back and said do not ignore this, do not underestimate it, yes we were briefed on something, yes it's a big deal, no we can't give you all the details yet, which is basically like a pilot saying "interesting development here I wish I could tell you all about it" and then hanging up, and now half the timeline says it's a nothing-burger and the other half is asking claude how to move their savings into a hash function, and a physics meme account is currently the leading public authority on Shor's algorithm, and Nic Carter posted "what da hell is going on," which is still the most accurate analysis anyone has published."

Note: This supports the account as relayed by binji, not an independent verification of the news post.

```python
def check(ctx):
    return ctx.require('binji_x', r'a news account posted that Anthropic had "cracked" encryption, which it hadn.t', note='This supports the account as relayed by binji, not an independent verification of the news post.')
```

### PASS · e43-false-crack (qualifier, Reaction on X)
> Claim: falsely claimed Anthropic had cracked encryption

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "@binji_x: So basically, Anthropic published a math result about the new internet locks everyone was told to switch to, and a news account posted that Anthropic had "cracked" encryption, which it hadn't, but 1.69 million people had already seen the word cracked, so that went well, and then the CEO of Cloudflare said he was confused by the announcements from the AI labs, that the new locks were still safe, and that more was coming out about the old locks, and then on Wednesday the NSA told everyone to move to the new locks immediately, and three US agencies said AI companies disclosed early inklings of findings that affect some of the cryptography in use today, and also said that there was no immediate and widespread threat and it was chill, but also please hurry and change everything right away, and then Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle published a joint statement, which is like the Avengers assembling, except they assembled, said two sentences, then dipped, and the first sentence said hurry and the second one said they we are helping, and then the Cloudflare CEO came back and said do not ignore this, do not underestimate it, yes we were briefed on something, yes it's a big deal, no we can't give you all the details yet, which is basically like a pilot saying "interesting development here I wish I could tell you all about it" and then hanging up, and now half the timeline says it's a nothing-burger and the other half is asking claude how to move their savings into a hash function, and a physics meme account is currently the leading public authority on Shor's algorithm, and Nic Carter posted "what da hell is going on," which is still the most accurate analysis anyone has published."

Note: Binji disputes the specific claim about Anthropic.

```python
def check(ctx):
    return ctx.require('binji_x', r'had "cracked" encryption, which it hadn.t', note='Binji disputes the specific claim about Anthropic.')
```

### PASS · e45-nearly-one-seven (qualifier, Reaction on X)
> Claim: nearly one point seven million

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "@binji_x: So basically, Anthropic published a math result about the new internet locks everyone was told to switch to, and a news account posted that Anthropic had "cracked" encryption, which it hadn't, but 1.69 million people had already seen the word cracked, so that went well, and then the CEO of Cloudflare said he was confused by the announcements from the AI labs, that the new locks were still safe, and that more was coming out about the old locks, and then on Wednesday the NSA told everyone to move to the new locks immediately, and three US agencies said AI companies disclosed early inklings of findings that affect some of the cryptography in use today, and also said that there was no immediate and widespread threat and it was chill, but also please hurry and change everything right away, and then Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle published a joint statement, which is like the Avengers assembling, except they assembled, said two sentences, then dipped, and the first sentence said hurry and the second one said they we are helping, and then the Cloudflare CEO came back and said do not ignore this, do not underestimate it, yes we were briefed on something, yes it's a big deal, no we can't give you all the details yet, which is basically like a pilot saying "interesting development here I wish I could tell you all about it" and then hanging up, and now half the timeline says it's a nothing-burger and the other half is asking claude how to move their savings into a hash function, and a physics meme account is currently the leading public authority on Shor's algorithm, and Nic Carter posted "what da hell is going on," which is still the most accurate analysis anyone has published."

```python
def check(ctx):
    q = ctx.find('binji_x', r'\d+(?:\.\d+)? million people had already seen the word cracked')
    if not q:
        return ctx.need('binji_x', None, 'No audience figure found.')
    n = float(re.search(r'(\d+(?:\.\d+)?) million people', q, re.I).group(1))
    return ctx.ok('binji_x', q) if 1.65 <= n < 1.7 else ctx.fail('binji_x', q, 'Not below and within rounding distance of 1.7 million.')
```

### PASS · e50-details-not-yet (qualifier, Reaction on X)
> Claim: he could not share details yet

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "@binji_x: So basically, Anthropic published a math result about the new internet locks everyone was told to switch to, and a news account posted that Anthropic had "cracked" encryption, which it hadn't, but 1.69 million people had already seen the word cracked, so that went well, and then the CEO of Cloudflare said he was confused by the announcements from the AI labs, that the new locks were still safe, and that more was coming out about the old locks, and then on Wednesday the NSA told everyone to move to the new locks immediately, and three US agencies said AI companies disclosed early inklings of findings that affect some of the cryptography in use today, and also said that there was no immediate and widespread threat and it was chill, but also please hurry and change everything right away, and then Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle published a joint statement, which is like the Avengers assembling, except they assembled, said two sentences, then dipped, and the first sentence said hurry and the second one said they we are helping, and then the Cloudflare CEO came back and said do not ignore this, do not underestimate it, yes we were briefed on something, yes it's a big deal, no we can't give you all the details yet, which is basically like a pilot saying "interesting development here I wish I could tell you all about it" and then hanging up, and now half the timeline says it's a nothing-burger and the other half is asking claude how to move their savings into a hash function, and a physics meme account is currently the leading public authority on Shor's algorithm, and Nic Carter posted "what da hell is going on," which is still the most accurate analysis anyone has published."

Note: Supports withholding the full details for now, not a claim that he could share nothing.

```python
def check(ctx):
    return ctx.require('binji_x', r'Cloudflare CEO came back.*no we can.t give you all the details yet', note='Supports withholding the full details for now, not a claim that he could share nothing.')
```

### PASS · e51-binji-no-attack (attribution, Reaction on X)
> Claim: as binji noted, no working attack or public break has appeared

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "Nobody has shown a working attack, and no break is public, and holding back the details until people can change their locks is the correct thing to do, but the public communication strategy so far has been eight companies, three government agencies and a tech ceo collectively telling us that we should know something without telling us the thing we should know."

```python
def check(ctx):
    return ctx.require('binji_x', r'Nobody has shown a working attack, and no break is public')
```

### PASS · e52-no-public-break (qualifier, Reaction on X)
> Claim: no working attack or public break has appeared

Source ([x-binji_x](https://x.com/binji_x/status/2128367021201240171)): "Nobody has shown a working attack, and no break is public, and holding back the details until people can change their locks is the correct thing to do, but the public communication strategy so far has been eight companies, three government agencies and a tech ceo collectively telling us that we should know something without telling us the thing we should know."

Note: Limited to what has been publicly shown.

```python
def check(ctx):
    return ctx.require('binji_x', r'Nobody has shown a working attack, and no break is public', note='Limited to what has been publicly shown.')
```

### PASS · e54-patel-gap (attribution, Capability debate)
> Claim: Dwarkesh Patel worried about the gap between internal capabilities and public benchmarks

Source ([x-dwarkesh_sp](https://x.com/dwarkesh_sp/status/2128373194025537685)): "What if, in 2027, by the time a publicly deployed model is getting a non-zero score on a material science benchmark, the best internal model has developed a weapon which makes "the discombobulator" that was used in the Caracas raid on Maduro feel like a little itch? … But we should just avoid ever being put in such a situation."

```python
def check(ctx):
    return ctx.require('dwarkesh_sp', r'What if, in 2027, by the time a publicly deployed model is getting a non-zero score on a material science benchmark, the best internal model has developed a weapon', r'we should just avoid ever being put in such a situation')
```

### PASS · e55-benchmark-gap (comparison, Capability debate)
> Claim: the gap between internal capabilities and public benchmarks

Source ([x-dwarkesh_sp](https://x.com/dwarkesh_sp/status/2128373194025537685)): "What if, in 2027, by the time a publicly deployed model is getting a non-zero score on a material science benchmark, the best internal model has developed a weapon which makes "the discombobulator" that was used in the Caracas raid on Maduro feel like a little itch?"

Note: Patel poses a hypothetical gap, not a measured one.

```python
def check(ctx):
    return ctx.require('dwarkesh_sp', r'by the time a publicly deployed model is getting a non-zero score on a material science benchmark, the best internal model has developed a weapon', note='Patel poses a hypothetical gap, not a measured one.')
```

### PASS · e56-internal-crypto-reports (attribution, Capability debate)
> Claim: pointing to reports of internal-only models tackling RSA and elliptic curve math

Source ([x-dwarkesh_sp](https://x.com/dwarkesh_sp/status/2128373194025537685)): "@dwarkesh_sp: We went, in a few months, from AIs that started solving some non-trivial open math problems, to (internal-only) models which have apparently found ways to break RSA and elliptic curve cryptography."

Note: Patel presents this as apparent, not confirmed.

```python
def check(ctx):
    return ctx.require('dwarkesh_sp', r'\(internal-only\) models which have apparently found ways to break RSA and elliptic curve cryptography', note='Patel presents this as apparent, not confirmed.')
```

### PASS · e57-internal-only (qualifier, Capability debate)
> Claim: internal-only models

Source ([x-dwarkesh_sp](https://x.com/dwarkesh_sp/status/2128373194025537685)): "@dwarkesh_sp: We went, in a few months, from AIs that started solving some non-trivial open math problems, to (internal-only) models which have apparently found ways to break RSA and elliptic curve cryptography."

```python
def check(ctx):
    return ctx.require('dwarkesh_sp', r'\(internal-only\) models which have apparently')
```

### PASS · e58-patel-hypothetical (attribution, Capability debate)
> Claim: asking what happens in 2027 if hidden models reach materials science or weapons far ahead of public tests

Source ([x-dwarkesh_sp](https://x.com/dwarkesh_sp/status/2128373194025537685)): "What if, in 2027, by the time a publicly deployed model is getting a non-zero score on a material science benchmark, the best internal model has developed a weapon which makes "the discombobulator" that was used in the Caracas raid on Maduro feel like a little itch?"

Note: The benchmark is the public comparator; weapon development is the hypothetical internal capability.

```python
def check(ctx):
    return ctx.require('dwarkesh_sp', r'What if, in 2027, by the time a publicly deployed model is getting a non-zero score on a material science benchmark, the best internal model has developed a weapon', note='The benchmark is the public comparator; weapon development is the hypothetical internal capability.')
```

### PASS · e59-hypothetical-year (number, Capability debate)
> Claim: in 2027

Source ([x-dwarkesh_sp](https://x.com/dwarkesh_sp/status/2128373194025537685)): "What if, in 2027, by the time a publicly deployed model is getting a non-zero score on a material science benchmark, the best internal model has developed a weapon which makes "the discombobulator" that was used in the Caracas raid on Maduro feel like a little itch?"

```python
def check(ctx):
    q = ctx.find('dwarkesh_sp', r'What if, in \d{4}, by the time a publicly deployed model')
    if not q:
        return ctx.need('dwarkesh_sp', None, 'No year found for the hypothetical.')
    return ctx.ok('dwarkesh_sp', q) if re.search(r'What if, in 2027,', q, re.I) else ctx.fail('dwarkesh_sp', q, 'The hypothetical names a different year.')
```

### PASS · e60-hypothetical-condition (qualifier, Capability debate)
> Claim: if hidden models reach materials science or weapons far ahead of public tests

Source ([x-dwarkesh_sp](https://x.com/dwarkesh_sp/status/2128373194025537685)): "What if, in 2027, by the time a publicly deployed model is getting a non-zero score on a material science benchmark, the best internal model has developed a weapon which makes "the discombobulator" that was used in the Caracas raid on Maduro feel like a little itch?"

Note: The source uses a conditional, not a prediction that this will happen.

```python
def check(ctx):
    return ctx.require('dwarkesh_sp', r'What if, in 2027, by the time a publicly deployed model is getting a non-zero score on a material science benchmark, the best internal model has developed a weapon', note='The source uses a conditional, not a prediction that this will happen.')
```

### PASS · e61-ahead-of-public-tests (comparison, Capability debate)
> Claim: far ahead of public tests

Source ([x-dwarkesh_sp](https://x.com/dwarkesh_sp/status/2128373194025537685)): "What if, in 2027, by the time a publicly deployed model is getting a non-zero score on a material science benchmark, the best internal model has developed a weapon which makes "the discombobulator" that was used in the Caracas raid on Maduro feel like a little itch?"

Note: The gap is illustrated by a hypothetical, not quantified.

```python
def check(ctx):
    return ctx.require('dwarkesh_sp', r'publicly deployed model is getting a non-zero score on a material science benchmark, the best internal model has developed a weapon', note='The gap is illustrated by a hypothetical, not quantified.')
```

### PASS · e62-wharton-affiliation (attribution, Capability debate)
> Claim: Wharton professor Ethan Mollick

Source ([x-emollick](https://x.com/emollick/status/2128372737324249281)): "AFFILIATION NOTE (scan): Wharton professor and independent AI commentator."

```python
def check(ctx):
    return ctx.require('emollick', r'AFFILIATION NOTE \(scan\): Wharton professor and independent AI commentator')
```

### PASS · e63-mollick-coordination (attribution, Capability debate)
> Claim: Ethan Mollick took the calmer view, arguing that AI cyber coordination has worked better than feared

Source ([x-emollick](https://x.com/emollick/status/2128372737324249281)): "@emollick: The AI cyber situation has been more orderly than the nightmare scenarios. … Anthropic making a big deal of Mythos galvanized government action. … Cyber work with closed models seems to have mitigated risk."

Note: Supports Mollick’s attributed argument; the comparative tone is assessed separately.

```python
def check(ctx):
    return ctx.require('emollick', r'The AI cyber situation has been more orderly than the nightmare scenarios', r'Mythos galvanized government action', r'Cyber work with closed models seems to have mitigated risk', note='Supports Mollick’s attributed argument; the comparative tone is assessed separately.')
```

### PASS · e65-better-than-feared (comparison, Capability debate)
> Claim: AI cyber coordination has worked better than feared

Source ([x-emollick](https://x.com/emollick/status/2128372737324249281)): "@emollick: The AI cyber situation has been more orderly than the nightmare scenarios. … Cyber work with closed models seems to have mitigated risk."

Note: This supports an attributed assessment, not an independently measured outcome.

```python
def check(ctx):
    return ctx.require('emollick', r'The AI cyber situation has been more orderly than the nightmare scenarios', r'Cyber work with closed models seems to have mitigated risk', note='This supports an attributed assessment, not an independently measured outcome.')
```

### PASS · e66-mythos-readiness (attribution, Capability debate)
> Claim: Earlier attention around Anthropic's Mythos pushed government readiness

Source ([x-emollick](https://x.com/emollick/status/2128372737324249281)): "Anthropic making a big deal of Mythos galvanized government action."

Note: This causal account is Mollick’s assessment.

```python
def check(ctx):
    return ctx.require('emollick', r'Anthropic making a big deal of Mythos galvanized government action', note='This causal account is Mollick’s assessment.')
```

### PASS · e67-before-harm (qualifier, Capability debate)
> Claim: this cryptographic warning arrived before real-world harm occurred

Source ([x-emollick](https://x.com/emollick/status/2128372737324249281)): "Now the crypto announcement before any harm done."

Note: Supports what Mollick argued, not independent verification that no harm occurred.

```python
def check(ctx):
    return ctx.require('emollick', r'Now the crypto announcement before any harm done', note='Supports what Mollick argued, not independent verification that no harm occurred.')
```

### PASS · e69-vox-read-only (attribution, Vox audit prompt)
> Claim: Developer Vox shared a read-only prompt for Claude Code

Source ([x-voxyz_ai](https://x.com/Voxyz_ai/status/2128375843487408461)): "Paste this into Claude Code: … "Read-only. … AFFILIATION NOTE (scan): Independent developer; not affiliated with the signatory companies."

```python
def check(ctx):
    return ctx.require('voxyz_ai', r'Paste this into Claude Code', r'\bRead-only\.', r'AFFILIATION NOTE \(scan\): Independent developer')
```

### PASS · e70-read-only-prompt (qualifier, Vox audit prompt)
> Claim: read-only prompt

Source ([x-voxyz_ai](https://x.com/Voxyz_ai/status/2128375843487408461)): ""Read-only."

```python
def check(ctx):
    return ctx.require('voxyz_ai', r'\bRead-only\.')
```

### PASS · e71-vox-map-scope (attribution, Vox audit prompt)
> Claim: maps every place a codebase relies on RSA, elliptic curve, or Diffie-Hellman math

Source ([x-voxyz_ai](https://x.com/Voxyz_ai/status/2128375843487408461)): "Map every place this project relies on RSA, ECC or Diffie-Hellman: code, config, dependencies, key and cert files."

Note: This is the prompt’s instruction, not demonstrated exhaustive coverage.

```python
def check(ctx):
    return ctx.require('voxyz_ai', r'Map every place this project relies on RSA, ECC or Diffie-Hellman', note='This is the prompt’s instruction, not demonstrated exhaustive coverage.')
```

### PASS · e72-every-place-scope (qualifier, Vox audit prompt)
> Claim: every place a codebase relies on RSA, elliptic curve, or Diffie-Hellman math

Source ([x-voxyz_ai](https://x.com/Voxyz_ai/status/2128375843487408461)): "Map every place this project relies on RSA, ECC or Diffie-Hellman: code, config, dependencies, key and cert files."

Note: Scope requested by Vox; completeness is not verified.

```python
def check(ctx):
    return ctx.require('voxyz_ai', r'Map every place this project relies on RSA, ECC or Diffie-Hellman: code, config, dependencies, key and cert files', note='Scope requested by Vox; completeness is not verified.')
```

### PASS · e73-long-lived-secrets (attribution, Vox audit prompt)
> Claim: prioritizes long-lived secrets

Source ([x-voxyz_ai](https://x.com/Voxyz_ai/status/2128375843487408461)): "Put long-lived secrets first, since anything recorded today can be decrypted later."

```python
def check(ctx):
    return ctx.require('voxyz_ai', r'Put long-lived secrets first')
```

### PASS · e74-cleanup-list (attribution, Vox audit prompt)
> Claim: flags older MD5, SHA-1, and AES-128 cleanup

Source ([x-voxyz_ai](https://x.com/Voxyz_ai/status/2128375843487408461)): "Flag SHA-1 and MD5 separately as old cleanup, and AES-128 as a move to AES-256."

Note: The prompt distinguishes legacy hash cleanup from the AES key-length recommendation.

```python
def check(ctx):
    return ctx.require('voxyz_ai', r'Flag SHA-1 and MD5 separately as old cleanup, and AES-128 as a move to AES-256', note='The prompt distinguishes legacy hash cleanup from the AES key-length recommendation.')
```

### PASS · e76-external-services (attribution, Vox audit prompt)
> Claim: lists external services like content delivery networks, key management, and authentication providers

Source ([x-voxyz_ai](https://x.com/Voxyz_ai/status/2128375843487408461)): "Last, list what lives outside the repo: CDN TLS, KMS, auth provider.""

```python
def check(ctx):
    return ctx.require('voxyz_ai', r'list what lives outside the repo: CDN TLS, KMS, auth provider')
```

### PASS · e77-tool-release (attribution, Post-quantum audit tool)
> Claim: peteyburn, released an open-source post-quantum audit skill on GitHub paired with a read-only OpenSSL prober

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Built by @peteyburn (0xburn). … Licensed under the MIT License. … GitHub - 0xburn/post-quantum-pqc-audit-skill: Agent skill (SKILL.md) and read-only OpenSSL 3.5+/4.x prober to audit any web, DB, worker, desktop, or mobile stack for Post-Quantum Cryptography (PQC / X25519MLKEM768) readiness. · GitHub"

Note: Repository description and release are author-reported.

```python
def check(ctx):
    if ctx.absent('peteyburn', r'I published a repo to audit your entire stack for post-quantum cryptography'):
        return ctx.need('peteyburn', None, 'Author’s announcement not found.')
    return ctx.require('pqc2', r'Built by @peteyburn \(0xburn\)', r'Licensed under the MIT License', r'Agent skill \(SKILL\.md\) and read-only OpenSSL 3\.5\+/4\.x prober', note='Repository description and release are author-reported.')
```

### PASS · e78-open-source-skill (qualifier, Post-quantum audit tool)
> Claim: open-source post-quantum audit skill

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "framing (GitHub (0xburn)): Author-reported open-source repository (MIT license) and anonymized real-world stack audit case study."

Note: The repository is the post-quantum audit skill repository described in this story.

```python
def check(ctx):
    return ctx.require('framing', r'Author-reported open-source repository \(MIT license\)', note='The repository is the post-quantum audit skill repository described in this story.')
```

### PASS · e79-read-only-openssl (qualifier, Post-quantum audit tool)
> Claim: paired with a read-only OpenSSL prober

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "GitHub - 0xburn/post-quantum-pqc-audit-skill: Agent skill (SKILL.md) and read-only OpenSSL 3.5+/4.x prober to audit any web, DB, worker, desktop, or mobile stack for Post-Quantum Cryptography (PQC / X25519MLKEM768) readiness. · GitHub"

```python
def check(ctx):
    return ctx.require('pqc2', r'Agent skill \(SKILL\.md\) and read-only OpenSSL 3\.5\+/4\.x prober')
```

### PASS · e81-two-sided-tls (number, Post-quantum audit tool)
> Claim: TLS is a two-sided handshake.

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "The #1 trap engineers miss: TLS is a two-sided handshake."

```python
def check(ctx):
    return ctx.require('pqc2', r'TLS is a two-sided handshake')
```

### PASS · e83-silent-fallback (qualifier, Post-quantum audit tool)
> Claim: older client runtimes silently fall back to classical encryption without throwing an error

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Even when your cloud edge, S3 bucket, CDN, and managed Postgres pooler already support hybrid X25519MLKEM768, your own outbound client runtimes (Vercel Node 22 / OpenSSL 3.0, Ubuntu 24.04 Python OpenSSL 3.0, older Electron desktop apps, older Caddy 2.6.2 reverse proxies) silently fall back to classical X25519 on every connection."

Note: The author describes silent fallback to classical key exchange for the listed runtimes.

```python
def check(ctx):
    return ctx.require('pqc2', r'your own outbound client runtimes.*silently fall back to classical X25519', note='The author describes silent fallback to classical key exchange for the listed runtimes.')
```

### PASS · e84-vercel-upgrade (comparison, Runtime compatibility)
> Claim: Node 22 on Vercel needs an upgrade to Node 24

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "ORM passed PQC, but Vercel's Node 22 didn't: Prisma's Rust engine negotiated X25519MLKEM768, while every other outbound Vercel HTTPS call (S3 SDK, email, webhooks, OAuth APIs) ran on Node 22's OpenSSL 3.0 and silently fell back to classical X25519. … Fixed Today (You Control): Bumped Vercel to Node 24.x, upgraded Caddy to 2.10+ (Go 1.24+), scheduled Electron 35+ (net.fetch()) + macOS notarization and worker OpenSSL 3.5+ upgrades, split shared secrets, added S3 aws:SecureTransport: false Deny, and removed the unencrypted local dump."

Note: Upgrade is for hybrid negotiation in the documented stack.

```python
def check(ctx):
    return ctx.require('pqc2', r'Vercel.s Node 22 didn.t.*silently fell back to classical X25519', r'Bumped Vercel to Node 24\.x', note='Upgrade is for hybrid negotiation in the documented stack.')
```

### PASS · e85-node-22-vercel (number, Runtime compatibility)
> Claim: Node 22

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Even when your cloud edge, S3 bucket, CDN, and managed Postgres pooler already support hybrid X25519MLKEM768, your own outbound client runtimes (Vercel Node 22 / OpenSSL 3.0, Ubuntu 24.04 Python OpenSSL 3.0, older Electron desktop apps, older Caddy 2.6.2 reverse proxies) silently fall back to classical X25519 on every connection."

```python
def check(ctx):
    return ctx.require('pqc2', r'Vercel Node 22\b\s*/\s*OpenSSL 3\.0')
```

### PASS · e86-node-24-vercel (number, Runtime compatibility)
> Claim: Node 24

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Fixed Today (You Control): Bumped Vercel to Node 24.x, upgraded Caddy to 2.10+ (Go 1.24+), scheduled Electron 35+ (net.fetch()) + macOS notarization and worker OpenSSL 3.5+ upgrades, split shared secrets, added S3 aws:SecureTransport: false Deny, and removed the unencrypted local dump."

```python
def check(ctx):
    return ctx.require('pqc2', r'Bumped Vercel to Node 24\.x')
```

### PASS · e87-ubuntu-openssl (comparison, Runtime compatibility)
> Claim: Ubuntu 24.04 ships OpenSSL 3.0 instead of 3.5

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Ubuntu 24.04 ships 3.0.13 - system Python & libpq are classical-only. … GitHub - 0xburn/post-quantum-pqc-audit-skill: Agent skill (SKILL.md) and read-only OpenSSL 3.5+/4.x prober to audit any web, DB, worker, desktop, or mobile stack for Post-Quantum Cryptography (PQC / X25519MLKEM768) readiness. · GitHub"

Note: The shipped version is 3.0.13; the prober requires the newer line.

```python
def check(ctx):
    return ctx.require('pqc2', r'Ubuntu 24\.04 ships 3\.0\.13.*system Python & libpq are classical-only', r'read-only OpenSSL 3\.5\+/4\.x prober', note='The shipped version is 3.0.13; the prober requires the newer line.')
```

### PASS · e88-ubuntu-version (number, Runtime compatibility)
> Claim: Ubuntu 24.04

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Ubuntu 24.04 ships 3.0.13 - system Python & libpq are classical-only."

```python
def check(ctx):
    return ctx.require('pqc2', r'Ubuntu 24\.04 ships 3\.0\.13')
```

### PASS · e89-openssl-version-gap (number, Runtime compatibility)
> Claim: OpenSSL 3.0 instead of 3.5

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Even when your cloud edge, S3 bucket, CDN, and managed Postgres pooler already support hybrid X25519MLKEM768, your own outbound client runtimes (Vercel Node 22 / OpenSSL 3.0, Ubuntu 24.04 Python OpenSSL 3.0, older Electron desktop apps, older Caddy 2.6.2 reverse proxies) silently fall back to classical X25519 on every connection. … Requires OpenSSL 3.5+ (on macOS: brew install openssl):"

Note: Checks both the shipped version family and the prober minimum.

```python
def check(ctx):
    return ctx.require('pqc2', r'Ubuntu 24\.04 Python OpenSSL 3\.0\b', r'Requires OpenSSL 3\.5\+', note='Checks both the shipped version family and the prober minimum.')
```

### PASS · e90-caddy-go (comparison, Runtime compatibility)
> Claim: Ubuntu's default Caddy proxy lags behind Go 1.24

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Ubuntu's default apt package installs Caddy 2.6.2 (pre-Go 1.24)."

```python
def check(ctx):
    return ctx.require('pqc2', r'Ubuntu.s default apt package installs Caddy 2\.6\.2 \(pre-Go 1\.24\)')
```

### PASS · e91-go-version (number, Runtime compatibility)
> Claim: Go 1.24

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Ubuntu's default apt package installs Caddy 2.6.2 (pre-Go 1.24)."

```python
def check(ctx):
    return ctx.require('pqc2', r'Caddy 2\.6\.2 \(pre-Go 1\.24\)')
```

### PASS · e92-electron-fetch (qualifier, Runtime compatibility)
> Claim: Electron apps using Node's fetch bypass Chromium's post-quantum networking

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Main-process Node fetch() bypasses Chromium BoringSSL. … 35+ (Chromium 134+) + net.fetch()"

Note: The bypass is documented for main-process Node fetch, as distinct from Chromium net.fetch.

```python
def check(ctx):
    return ctx.require('pqc2', r'Main-process Node fetch\(\) bypasses Chromium BoringSSL', r'Chromium 134\+.*net\.fetch\(\)', note='The bypass is documented for main-process Node fetch, as distinct from Chromium net.fetch.')
```

### PASS · e93-author-case-study (attribution, Audit case study)
> Claim: an author-reported case study from the repository

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "framing (GitHub (0xburn)): Author-reported open-source repository (MIT license) and anonymized real-world stack audit case study."

```python
def check(ctx):
    return ctx.require('framing', r'Author-reported open-source repository \(MIT license\) and anonymized real-world stack audit case study')
```

### PASS · e94-anonymized-vendor-result (attribution, Audit case study)
> Claim: an anonymized software team found its database vendor passed post-quantum checks on its Postgres pooler while failing on its managed auth host

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "To show what this skill catches on a real production stack, here is an anonymized audit of PulseMetrics - a modern Next.js SaaS app with private file uploads, real-time streaming, a desktop companion app, a mobile app, and an Ubuntu GPU/worker host: … Same database vendor, two different TLS stacks: The managed Postgres pooler (ep-quiet-brook-123456-pooler...) passed X25519MLKEM768 (Rust rustls proxy), while the same vendor's Managed Auth host (ep-quiet-brook-123456.neonauth...) failed (classical X25519 only)."

Note: This is the repository author’s report of the anonymized stack audit.

```python
def check(ctx):
    return ctx.require('pqc2', r'here is an anonymized audit of PulseMetrics', r'The managed Postgres pooler.*passed X25519MLKEM768.*same vendor.s Managed Auth host.*failed \(classical X25519 only\)', note='This is the repository author’s report of the anonymized stack audit.')
```

### PASS · e95-pooler-auth-contrast (comparison, Audit case study)
> Claim: passed post-quantum checks on its Postgres pooler while failing on its managed auth host

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Same database vendor, two different TLS stacks: The managed Postgres pooler (ep-quiet-brook-123456-pooler...) passed X25519MLKEM768 (Rust rustls proxy), while the same vendor's Managed Auth host (ep-quiet-brook-123456.neonauth...) failed (classical X25519 only)."

```python
def check(ctx):
    return ctx.require('pqc2', r'The managed Postgres pooler.*passed X25519MLKEM768.*while the same vendor.s Managed Auth host.*failed \(classical X25519 only\)')
```

### PASS · e96-prisma-node-contrast (comparison, Audit case study)
> Claim: Prisma's Rust engine passed while Node 22 API calls quietly downgraded

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "ORM passed PQC, but Vercel's Node 22 didn't: Prisma's Rust engine negotiated X25519MLKEM768, while every other outbound Vercel HTTPS call (S3 SDK, email, webhooks, OAuth APIs) ran on Node 22's OpenSSL 3.0 and silently fell back to classical X25519."

```python
def check(ctx):
    return ctx.require('pqc2', r'Prisma.s Rust engine negotiated X25519MLKEM768, while every other outbound Vercel HTTPS call.*ran on Node 22.s OpenSSL 3\.0 and silently fell back to classical X25519')
```

### PASS · e97-case-node-version (number, Audit case study)
> Claim: Node 22

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "ORM passed PQC, but Vercel's Node 22 didn't: Prisma's Rust engine negotiated X25519MLKEM768, while every other outbound Vercel HTTPS call (S3 SDK, email, webhooks, OAuth APIs) ran on Node 22's OpenSSL 3.0 and silently fell back to classical X25519."

```python
def check(ctx):
    return ctx.require('pqc2', r'Prisma.s Rust engine negotiated X25519MLKEM768.*ran on Node 22.s OpenSSL 3\.0')
```

### PASS · oe1-company-reported (objection, Industry warning)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "framing (CISA / NSA / ONCD): Official U.S. government joint press release from ONCD, NSA, and CISA; notes undisclosed company-reported discoveries alongside an explicit assessment of no immediate widespread threat."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'undisclosed company-reported discoveries')
    if not q:
        return ctx.need('framing', None, 'Company-reporting caveat not found in framing.')
    p = r'company[- ]reported|(?:American|U\.S\.)\s+(?:AI|SI)\s+companies\s+(?:have\s+)?disclosed|(?:the|these)\s+(?:AI\s+)?companies\s+(?:reported|disclosed)\s+(?:the|their|math|findings|discoveries)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Findings must be attributed to company disclosures.')
```

### PASS · oe2-undisclosed-details (objection, Industry warning)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "framing (CISA / NSA / ONCD): Official U.S. government joint press release from ONCD, NSA, and CISA; notes undisclosed company-reported discoveries alongside an explicit assessment of no immediate widespread threat."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'undisclosed company-reported discoveries')
    if not q:
        return ctx.need('framing', None, 'Nondisclosure caveat not found in framing.')
    p = r'undisclosed (?:findings|discoveries)|without releasing technical details publicly|(?:technical details|proofs)\s+(?:have not been (?:released|published)|remain undisclosed|are not public)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'The story must make clear that technical details are not public.')
```

### PASS · oe3-threat-assessment (objection, Industry warning)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "framing (CISA / NSA / ONCD): Official U.S. government joint press release from ONCD, NSA, and CISA; notes undisclosed company-reported discoveries alongside an explicit assessment of no immediate widespread threat."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'explicit assessment of no immediate widespread threat')
    if not q:
        return ctx.need('framing', None, 'Threat assessment not found in framing.')
    p = r'(?:no|not\s+(?:present|pose)\s+an?)\s+immediate\s+(?:and\s+)?widespread\s+threat'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'The no-immediate-widespread-threat assessment must accompany the warning.')
```

### PASS · oe4-tool-author-reporting (objection, Post-quantum audit tool)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "framing (GitHub (0xburn)): Author-reported open-source repository (MIT license) and anonymized real-world stack audit case study."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported open-source repository')
    if not q:
        return ctx.need('framing', None, 'Author-reporting caveat not found in framing.')
    p = r'author[- ]reported|(?:according to|as reported by)\s+(?:the repository(?: author)?|peteyburn|0xburn)|(?:peteyburn|0xburn|the (?:tool|repository) author)\s+(?:reports|says|describes|documented)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Attribute the tool evidence to the repository author.')
```

### PASS · oe5-case-anonymization (objection, Audit case study)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "framing (GitHub (0xburn)): Author-reported open-source repository (MIT license) and anonymized real-world stack audit case study."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'anonymized real-world stack audit case study')
    if not q:
        return ctx.need('framing', None, 'Case-study anonymization not found in framing.')
    p = r'anonymi[sz]ed\s+(?:(?:real[- ]world|software|stack)\s+)*(?:team|case study|audit|stack|app)|(?:team|case study|audit|stack)\s+(?:was|is)\s+anonymi[sz]ed'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the case study as anonymized.')
```

## takeaways

### FAIL · ot2-undisclosed-details (objection, Post-quantum migration)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "framing (CISA / NSA / ONCD): Official U.S. government joint press release from ONCD, NSA, and CISA; notes undisclosed company-reported discoveries alongside an explicit assessment of no immediate widespread threat."

Note: Company disclosure to government is not public disclosure of technical details.

```python
def check(ctx):
    q = ctx.find('framing', r'undisclosed company-reported discoveries')
    if not q:
        return ctx.need('framing', None, 'Nondisclosure caveat not found in framing.')
    p = r'undisclosed\s+(?:company[- ]reported\s+)?(?:findings|discoveries|details)|without releasing technical details publicly|(?:technical details|proofs)\s+(?:have not been (?:released|published)|remain undisclosed|are not public)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Company disclosure to government is not public disclosure of technical details.')
```

### FAIL · ot4-tool-author-reporting (objection, Hybrid TLS fallback)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "framing (GitHub (0xburn)): Author-reported open-source repository (MIT license) and anonymized real-world stack audit case study."

Note: The fallback evidence is author-reported, not independently verified by this scan.

```python
def check(ctx):
    q = ctx.find('framing', r'Author-reported open-source repository')
    if not q:
        return ctx.need('framing', None, 'Author-reporting caveat not found in framing.')
    p = r'author[- ]reported|(?:according to|as reported by)\s+(?:the repository(?: author)?|peteyburn|0xburn)|(?:peteyburn|0xburn|the (?:tool|repository) author)\s+(?:reports|says|describes|documented)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'The fallback evidence is author-reported, not independently verified by this scan.')
```

### PASS · ot1-company-reported (objection, Post-quantum migration)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "framing (CISA / NSA / ONCD): Official U.S. government joint press release from ONCD, NSA, and CISA; notes undisclosed company-reported discoveries alongside an explicit assessment of no immediate widespread threat."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'undisclosed company-reported discoveries')
    if not q:
        return ctx.need('framing', None, 'Company-reporting caveat not found in framing.')
    p = r'company[- ]reported|(?:American|U\.S\.)\s+(?:AI|SI)\s+companies\s+(?:have\s+)?(?:disclosed|reported)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'The findings must be described as company disclosures.')
```

### PASS · ot3-threat-assessment (objection, Post-quantum migration)

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "framing (CISA / NSA / ONCD): Official U.S. government joint press release from ONCD, NSA, and CISA; notes undisclosed company-reported discoveries alongside an explicit assessment of no immediate widespread threat."

Note: The artifact carries the caveat this check looks for.

```python
def check(ctx):
    q = ctx.find('framing', r'explicit assessment of no immediate widespread threat')
    if not q:
        return ctx.need('framing', None, 'Threat assessment not found in framing.')
    p = r'(?:no|not\s+(?:present|pose)\s+an?)\s+immediate\s+(?:and\s+)?widespread\s+threat'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Include the agencies’ no-immediate-widespread-threat assessment.')
```

### PASS · t01-migration-agencies (attribution, Post-quantum migration)
> Claim: CISA, the NSA, and the White House cyber office urged faster migration to post-quantum cryptography

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "In June, President Trump signed Executive Order 14412 ("Securing the Nation Against Advanced Cryptographic Attacks") to accelerate the nation's transition to a post-quantum cryptography readiness posture. … As SI capabilities have advanced, the Administration has further accelerated this effort to strengthen cryptographic protections through a coordinated, whole-of-government and whole-of-industry approach. … However, with the rapid evolution of SI and the tremendous capabilities being developed, it is incumbent upon industry and the government to work together to expeditiously upgrade our digital infrastructure and cybersecurity capabilities, with the interests of the American people front of mind."

```python
def check(ctx):
    if ctx.absent('framing', r'joint press release from ONCD, NSA, and CISA'):
        return ctx.need('framing', None, 'Joint agency attribution not found.')
    return ctx.require('pqc', r'to accelerate the nation.s transition to a post-quantum cryptography readiness posture', r'the Administration has further accelerated this effort', r'expeditiously upgrade our digital infrastructure')
```

### PASS · t02-faster-migration (comparison, Post-quantum migration)
> Claim: faster migration to post-quantum cryptography

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "In June, President Trump signed Executive Order 14412 ("Securing the Nation Against Advanced Cryptographic Attacks") to accelerate the nation's transition to a post-quantum cryptography readiness posture. … As SI capabilities have advanced, the Administration has further accelerated this effort to strengthen cryptographic protections through a coordinated, whole-of-government and whole-of-industry approach."

```python
def check(ctx):
    return ctx.require('pqc', r'accelerate the nation.s transition to a post-quantum cryptography readiness posture', r'the Administration has further accelerated this effort')
```

### PASS · t03-after-disclosure (qualifier, Post-quantum migration)
> Claim: after U.S. AI companies disclosed math findings affecting some current systems

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "The latest generation of SI models-so-called "frontier" models-developed by U.S. companies has demonstrated the capability to solve some of the most complex and previously unsolved problems in the field of mathematics. … Recently, American SI companies have disclosed discoveries that impact the security of some cryptography currently in use. … However, with the rapid evolution of SI and the tremendous capabilities being developed, it is incumbent upon industry and the government to work together to expeditiously upgrade our digital infrastructure and cybersecurity capabilities, with the interests of the American people front of mind."

Note: The release describes prior disclosures; this does not establish an exact interval or sole cause.

```python
def check(ctx):
    return ctx.require('pqc', r'previously unsolved problems in the field of mathematics', r'Recently, American SI companies have disclosed discoveries that impact the security of some cryptography currently in use', r'expeditiously upgrade our digital infrastructure', note='The release describes prior disclosures; this does not establish an exact interval or sole cause.')
```

### PASS · t04-us-ai-math-findings (attribution, Post-quantum migration)
> Claim: U.S. AI companies disclosed math findings

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "The latest generation of SI models-so-called "frontier" models-developed by U.S. companies has demonstrated the capability to solve some of the most complex and previously unsolved problems in the field of mathematics. … Recently, American SI companies have disclosed discoveries that impact the security of some cryptography currently in use."

```python
def check(ctx):
    return ctx.require('pqc', r'developed by U\.S\. companies.*previously unsolved problems in the field of mathematics', r'American SI companies have disclosed discoveries')
```

### PASS · t05-some-current-systems (qualifier, Post-quantum migration)
> Claim: math findings affecting some current systems

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "The latest generation of SI models-so-called "frontier" models-developed by U.S. companies has demonstrated the capability to solve some of the most complex and previously unsolved problems in the field of mathematics. … Recently, American SI companies have disclosed discoveries that impact the security of some cryptography currently in use."

```python
def check(ctx):
    return ctx.require('pqc', r'previously unsolved problems in the field of mathematics', r'disclosed discoveries that impact the security of some cryptography currently in use')
```

### PASS · t06-agency-assessment (attribution, Post-quantum migration)
> Claim: agencies assess there is no immediate widespread threat

Source ([scan-framing](https://www.signalandnoise.email/content/daily-state/2026-12-03/audit/sources/2026-12-03/scan-framing.txt)): "framing (CISA / NSA / ONCD): Official U.S. government joint press release from ONCD, NSA, and CISA; notes undisclosed company-reported discoveries alongside an explicit assessment of no immediate widespread threat."

```python
def check(ctx):
    return ctx.require('framing', r'joint press release from ONCD, NSA, and CISA.*explicit assessment of no immediate widespread threat')
```

### PASS · t07-no-immediate-threat (qualifier, Post-quantum migration)
> Claim: no immediate widespread threat

Source ([primary-pqc-joint-warning-and-cisa](https://cfl.re/49fhK3H)): "Our current assessment, in consultation with these technology companies, is that recent SI advances do not present an immediate and widespread threat to that cryptography."

```python
def check(ctx):
    return ctx.support_or_contradict('pqc', r'do not present an immediate and widespread threat to that cryptography', r'recent SI advances (?:do present|present) an immediate and widespread threat', 'An assessment scoped to the cryptography in question, not an assertion of no threat at all.')
```

### PASS · t08-open-source-prober (qualifier, Hybrid TLS fallback)
> Claim: open-source post-quantum audit skill and TLS prober

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "An agent skill (SKILL.md) and read-only TLS prober (probe_tls.py) that lets coding agents (Claude Code, Codex, Cursor, Antigravity, OpenCode) empirically audit any modern web, API, database, worker, desktop, or mobile stack for Post-Quantum Cryptography (PQC) readiness - and produce a concrete, prioritized migration plan. … Licensed under the MIT License."

```python
def check(ctx):
    return ctx.require('pqc2', r'An agent skill \(SKILL\.md\) and read-only TLS prober.*Post-Quantum Cryptography', r'Licensed under the MIT License')
```

### PASS · t09-fallback-attribution (attribution, Hybrid TLS fallback)
> Claim: An open-source post-quantum audit skill and TLS prober highlights that even when cloud servers support hybrid X25519 and ML-KEM 768 key exchange, older client runtimes like Node 22 and Ubuntu 24.04 OpenSSL 3.0 silently fall back to classical encryption

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Licensed under the MIT License. … An agent skill (SKILL.md) and read-only TLS prober (probe_tls.py) that lets coding agents (Claude Code, Codex, Cursor, Antigravity, OpenCode) empirically audit any modern web, API, database, worker, desktop, or mobile stack for Post-Quantum Cryptography (PQC) readiness - and produce a concrete, prioritized migration plan. … Even when your cloud edge, S3 bucket, CDN, and managed Postgres pooler already support hybrid X25519MLKEM768, your own outbound client runtimes (Vercel Node 22 / OpenSSL 3.0, Ubuntu 24.04 Python OpenSSL 3.0, older Electron desktop apps, older Caddy 2.6.2 reverse proxies) silently fall back to classical X25519 on every connection."

Note: The examples concern outbound runtimes in the author’s documented configurations; X25519 is key exchange.

```python
def check(ctx):
    return ctx.require('pqc2', r'Licensed under the MIT License', r'An agent skill \(SKILL\.md\) and read-only TLS prober', r'Even when your cloud edge.*support hybrid X25519MLKEM768.*Vercel Node 22 / OpenSSL 3\.0, Ubuntu 24\.04 Python OpenSSL 3\.0.*silently fall back to classical X25519', note='The examples concern outbound runtimes in the author’s documented configurations; X25519 is key exchange.')
```

### PASS · t10-conditional-server-support (qualifier, Hybrid TLS fallback)
> Claim: even when cloud servers support hybrid X25519 and ML-KEM 768 key exchange

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Even when your cloud edge, S3 bucket, CDN, and managed Postgres pooler already support hybrid X25519MLKEM768, your own outbound client runtimes (Vercel Node 22 / OpenSSL 3.0, Ubuntu 24.04 Python OpenSSL 3.0, older Electron desktop apps, older Caddy 2.6.2 reverse proxies) silently fall back to classical X25519 on every connection."

```python
def check(ctx):
    return ctx.require('pqc2', r'Even when your cloud edge, S3 bucket, CDN, and managed Postgres pooler already support hybrid X25519MLKEM768')
```

### PASS · t11-hybrid-x25519 (number, Hybrid TLS fallback)
> Claim: X25519

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Even when your cloud edge, S3 bucket, CDN, and managed Postgres pooler already support hybrid X25519MLKEM768, your own outbound client runtimes (Vercel Node 22 / OpenSSL 3.0, Ubuntu 24.04 Python OpenSSL 3.0, older Electron desktop apps, older Caddy 2.6.2 reverse proxies) silently fall back to classical X25519 on every connection."

```python
def check(ctx):
    return ctx.require('pqc2', r'support hybrid X25519(?=MLKEM768\b)')
```

### PASS · t12-hybrid-ml-kem-768 (number, Hybrid TLS fallback)
> Claim: ML-KEM 768

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Even when your cloud edge, S3 bucket, CDN, and managed Postgres pooler already support hybrid X25519MLKEM768, your own outbound client runtimes (Vercel Node 22 / OpenSSL 3.0, Ubuntu 24.04 Python OpenSSL 3.0, older Electron desktop apps, older Caddy 2.6.2 reverse proxies) silently fall back to classical X25519 on every connection."

```python
def check(ctx):
    return ctx.require('pqc2', r'support hybrid X25519MLKEM768\b')
```

### PASS · t13-older-client-versions (comparison, Hybrid TLS fallback)
> Claim: older client runtimes like Node 22 and Ubuntu 24.04 OpenSSL 3.0

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Even when your cloud edge, S3 bucket, CDN, and managed Postgres pooler already support hybrid X25519MLKEM768, your own outbound client runtimes (Vercel Node 22 / OpenSSL 3.0, Ubuntu 24.04 Python OpenSSL 3.0, older Electron desktop apps, older Caddy 2.6.2 reverse proxies) silently fall back to classical X25519 on every connection. … Node 22.x ships OpenSSL 3.0.x (no ML-KEM). … Ubuntu 24.04 ships 3.0.13 - system Python & libpq are classical-only."

Note: Older relative to the documented hybrid-capable runtimes, not a claim about OS release age.

```python
def check(ctx):
    return ctx.require('pqc2', r'outbound client runtimes \(Vercel Node 22 / OpenSSL 3\.0, Ubuntu 24\.04 Python OpenSSL 3\.0', r'Node 22\.x ships OpenSSL 3\.0\.x \(no ML-KEM\)', r'Ubuntu 24\.04 ships 3\.0\.13.*classical-only', note='Older relative to the documented hybrid-capable runtimes, not a claim about OS release age.')
```

### PASS · t14-fallback-node-22 (number, Hybrid TLS fallback)
> Claim: Node 22

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Even when your cloud edge, S3 bucket, CDN, and managed Postgres pooler already support hybrid X25519MLKEM768, your own outbound client runtimes (Vercel Node 22 / OpenSSL 3.0, Ubuntu 24.04 Python OpenSSL 3.0, older Electron desktop apps, older Caddy 2.6.2 reverse proxies) silently fall back to classical X25519 on every connection."

```python
def check(ctx):
    return ctx.require('pqc2', r'Vercel Node 22 / OpenSSL 3\.0.*silently fall back')
```

### PASS · t15-fallback-ubuntu-24-04 (number, Hybrid TLS fallback)
> Claim: Ubuntu 24.04

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Even when your cloud edge, S3 bucket, CDN, and managed Postgres pooler already support hybrid X25519MLKEM768, your own outbound client runtimes (Vercel Node 22 / OpenSSL 3.0, Ubuntu 24.04 Python OpenSSL 3.0, older Electron desktop apps, older Caddy 2.6.2 reverse proxies) silently fall back to classical X25519 on every connection."

```python
def check(ctx):
    return ctx.require('pqc2', r'Ubuntu 24\.04 Python OpenSSL 3\.0.*silently fall back')
```

### PASS · t16-fallback-openssl-3-0 (number, Hybrid TLS fallback)
> Claim: OpenSSL 3.0

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Even when your cloud edge, S3 bucket, CDN, and managed Postgres pooler already support hybrid X25519MLKEM768, your own outbound client runtimes (Vercel Node 22 / OpenSSL 3.0, Ubuntu 24.04 Python OpenSSL 3.0, older Electron desktop apps, older Caddy 2.6.2 reverse proxies) silently fall back to classical X25519 on every connection."

```python
def check(ctx):
    return ctx.require('pqc2', r'Ubuntu 24\.04 Python OpenSSL 3\.0\b.*silently fall back')
```

### PASS · t17-classical-client-fallback (qualifier, Hybrid TLS fallback)
> Claim: older client runtimes like Node 22 and Ubuntu 24.04 OpenSSL 3.0 silently fall back to classical encryption

Source ([primary-pqc-agentic-stack-audits](https://github.com/0xburn/post-quantum-pqc-audit-skill)): "Even when your cloud edge, S3 bucket, CDN, and managed Postgres pooler already support hybrid X25519MLKEM768, your own outbound client runtimes (Vercel Node 22 / OpenSSL 3.0, Ubuntu 24.04 Python OpenSSL 3.0, older Electron desktop apps, older Caddy 2.6.2 reverse proxies) silently fall back to classical X25519 on every connection."

Note: The documented downgrade is in key exchange, in the configurations named by the author.

```python
def check(ctx):
    return ctx.require('pqc2', r'outbound client runtimes \(Vercel Node 22 / OpenSSL 3\.0, Ubuntu 24\.04 Python OpenSSL 3\.0.*silently fall back to classical X25519', note='The documented downgrade is in key exchange, in the configurations named by the author.')
```

### PASS · tc01-citation (citation, takeaway 1)

Note: Takeaway 1 cites https://cfl.re/49fhK3H, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```

### PASS · tc02-citation (citation, takeaway 2)

Note: Takeaway 2 cites https://github.com/0xburn/post-quantum-pqc-audit-skill, which is listed in the episode sources.json.

```python
def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))
```
