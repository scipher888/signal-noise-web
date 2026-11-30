import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-selune-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'Selune', 'quote': "Charles Hoskinson's version 0.2.0 release of Selune"}


def check(ctx):
    return ctx.require('iohk_charles', r'Project creator \(Charles Hoskinson\) announcing Selûne v0\.2\.0')


if __name__ == '__main__':
    run_cli(CLAIM, check)
