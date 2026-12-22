import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe10-synthetic-stories', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude Constitution', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'plans to remove synthetic stories from its training pipeline')
    p = r'(?:plans? to|planning to|intends? to).{0,50}remov.{0,40}synthetic stories.{0,60}training'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'State that removal of synthetic stories is planned, not already complete.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
