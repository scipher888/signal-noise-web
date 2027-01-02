import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-audit-coauthor', 'artifact': 'episode', 'type': 'attribution', 'story': 'Closed AI harnesses', 'quote': 'November audit co-author alekseimai'}


def check(ctx):
    return ctx.require('closed2', r'alekseimai commented on Jan 2, 2027', r'our November audit \(@NeHumorist and I put codex-local-audit together back in late Nov\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
