import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-published-today', 'artifact': 'episode', 'type': 'attribution', 'story': 'Bottega', 'quote': 'published today by the botiverse project'}


def check(ctx):
    return ctx.require('bottega', r'botiverse/bottega', r'(?:published|released)\s+(?:today|(?:on )?30 Nov(?:ember)? 2026)', note='Repository ownership alone does not date publication.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
