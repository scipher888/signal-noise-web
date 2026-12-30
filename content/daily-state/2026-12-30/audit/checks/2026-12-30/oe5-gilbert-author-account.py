import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe5-gilbert-author-account', 'artifact': 'episode', 'type': 'objection', 'story': 'Anthropic telemetry and retention', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported account and vendor-risk critique')
    p = r'Gilbert[^.!?\n]{0,45}(?:cited|reported|described)[^.!?\n]{0,80}Little Mochi Scrubs|Little Mochi Scrubs[^.!?\n]{0,100}according to Gilbert'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the Little Mochi account as an incident Gilbert cited, not as independently verified reporting.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
