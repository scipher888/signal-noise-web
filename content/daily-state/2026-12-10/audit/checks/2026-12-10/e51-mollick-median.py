import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-mollick-median', 'artifact': 'episode', 'type': 'number', 'story': 'Efficiency comparisons', 'quote': 'a median of zero point three three watt-hours'}


def check(ctx):
    return ctx.require('emollick', r'median query of 0\.33 Wh')


if __name__ == '__main__':
    run_cli(CLAIM, check)
