import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-observational-limits', 'artifact': 'episode', 'type': 'objection', 'story': 'Agent scaling', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'observational volume blends model, software, and team-size effects')
    if not q:
        return ctx.need('framing', None, 'Missing observational caveat.')
    return ctx.ok('framing', q) if ctx.art_has(r'observational.{0,120}models?.{0,40}(?:software|harnesses).{0,40}team[ -]sizes?') and ctx.art_has(r'block(?:s|ing) causal claims|(?:cannot|can.t|difficult to) isolate|does not establish caus') else ctx.fail('framing', q, 'Identify all three confounds and the causal limitation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
