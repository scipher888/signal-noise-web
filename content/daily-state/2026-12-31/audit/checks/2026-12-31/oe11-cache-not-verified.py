import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe11-cache-not-verified', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude telemetry', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'not independently verified')
    r = r'(?:Bellamy|Sift|cache|beacon|telemetry).{0,220}(?:not independently verified|independent verification is still needed|requires? independent verification)'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'State that the cache interpretation has not been independently verified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
