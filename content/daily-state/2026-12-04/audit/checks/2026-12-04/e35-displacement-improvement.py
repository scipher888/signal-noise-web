import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-displacement-improvement', 'artifact': 'episode', 'type': 'number', 'story': 'Crashtral', 'quote': 'two point seven percent on displacement'}


def check(ctx):
    return ctx.require('mistral', r'more accurate than the specialists, by 2\.7% for displacement')


if __name__ == '__main__':
    run_cli(CLAIM, check)
