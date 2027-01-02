import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-codex-retention', 'artifact': 'episode', 'type': 'objection', 'story': 'Closed AI harnesses', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'server-side retention unverified externally')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:server-side |server |Codex )?retention.{0,45}(?:unverified|unknown|not independently confirmed)|no (?:independent )?evidence.{0,75}(?:diffs?|content).{0,35}retained') else ctx.fail('framing', q, 'Distinguish observed uploads from unverified server-side retention.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
