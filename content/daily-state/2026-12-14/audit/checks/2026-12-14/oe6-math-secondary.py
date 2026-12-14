import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-math-secondary', 'artifact': 'episode', 'type': 'objection', 'story': 'AI math synthesis', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Secondary summary of Steven Strogatz.s commentary')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:summarized|profiled|reported|covered).{0,70}by OfficeChai|OfficeChai.{0,90}(?:summarized|profiled|reported on).{0,90}Strogatz') else ctx.fail('framing', q, 'Identify OfficeChai as secondary coverage of Strogatz’s commentary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
