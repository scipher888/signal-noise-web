import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-award-update', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Conjectures', 'quote': 'clarified in an update today as separate pools'}


def check(ctx):
    return ctx.require('claude', r'Updated on 18 December 2026: This post now clarifies that the \$120,000 in grants.*is in addition to the \$100,000 in Claude credits', note='Separate cash and credit components per award, not separate program-wide funding totals.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
