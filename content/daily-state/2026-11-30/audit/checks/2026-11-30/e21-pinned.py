import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-pinned', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Bottega', 'quote': 'pinning notes, plans, and the journal so they cannot be closed'}


def check(ctx):
    return ctx.require('bottega', r'agent cannot close\s+its notes, plan or journal')


if __name__ == '__main__':
    run_cli(CLAIM, check)
