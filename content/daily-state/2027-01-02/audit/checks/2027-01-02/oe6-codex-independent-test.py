import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-codex-independent-test', 'artifact': 'episode', 'type': 'objection', 'story': 'Closed AI harnesses', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Independent security researcher reproduction on GitHub')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:independent (?:security )?researcher|jimmykane).{0,130}(?:reproduced|reported|traced).{0,75}(?:diff|upload)') else ctx.fail('framing', q, 'Identify the Codex upload finding as independently reported, not a company audit.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
