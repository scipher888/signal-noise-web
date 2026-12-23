import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-like-count', 'artifact': 'episode', 'type': 'number', 'story': 'Claude science backlash', 'quote': 'over nine thousand likes'}


def check(ctx):
    return ctx.require('antinuous_', r'\b(?:9,?00[1-9]|9,?0[1-9]\d{2}|9,?[1-9]\d{2}|[1-9]\d{1,2},\d{3}|[1-9]\d{4,}) likes\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
