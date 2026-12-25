import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e134-supporters-rental', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia pivot', 'quote': 'Supporters see recurring rental revenue and specialized enterprise models'}


def check(ctx):
    return ctx.require('nvidia', r'a shift he hopes builds “one of the largest recurring revenues businesses in the world”', r'Baker argued a near-frontier run lets firms like Walmart, ExxonMobil and Ford post-train their own models', note='The views are attributed to Huang and Baker respectively.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
