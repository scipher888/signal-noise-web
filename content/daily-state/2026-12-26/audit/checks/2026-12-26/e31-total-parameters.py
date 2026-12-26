import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-total-parameters', 'artifact': 'episode', 'type': 'number', 'story': 'Ling-3.3-flash', 'quote': 'five hundred sixty billion total parameters'}


def check(ctx):
    return ctx.require('ling', r'560B total parameters')


if __name__ == '__main__':
    run_cli(CLAIM, check)
