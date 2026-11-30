import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-lease-limits', 'artifact': 'episode', 'type': 'number', 'story': 'Selune', 'quote': 'capped at thirty turns, sixty-four thousand tokens, or thirty minutes'}


def check(ctx):
    return ctx.require('selune', r'leases bounded by 30 turns, 64,000 tokens, or 30 minutes')


if __name__ == '__main__':
    run_cli(CLAIM, check)
