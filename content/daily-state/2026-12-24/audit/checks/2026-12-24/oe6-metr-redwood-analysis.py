import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-metr-redwood-analysis', 'artifact': 'episode', 'type': 'objection', 'story': 'METR audit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Technical analysis by Redwood Research CEO Buck Shlegeris; independent of Anthropic')
    return ctx.ok('framing', q) if ctx.art_has(r'Redwood Research[^.!?]{0,110}Buck Shlegeris|Buck Shlegeris[^.!?]{0,110}(?:Redwood Research|independent of Anthropic)') else ctx.fail('framing', q, 'Identify Shlegeris as an outside analyst rather than an Anthropic or METR spokesperson.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
