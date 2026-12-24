import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-no-evidence-of-evasion', 'artifact': 'episode', 'type': 'qualifier', 'story': 'EIM-1 retrospective', 'quote': 'no malicious evasion or autonomous containment breach'}


def check(ctx):
    q = ctx.find('openai22', r'no indication that EIM-1 independently bypassed containment')
    s = ctx.art_sentence('no malicious evasion or autonomous containment breach') or ''
    if q and re.search(r'OpenAI found no', s, re.I) and ctx.find('openai22', r'did not find any sign of malicious agent activity'):
        return ctx.ok('openai22', q, 'Pass as OpenAI’s reported finding, not as a categorical exclusion.')
    return ctx.need('openai22', q, 'Check whether the artifact preserves the evidence limit.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
