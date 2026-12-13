import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-abc-acknowledgment', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math manuscripts', 'quote': 'a prior contribution the abc paper now acknowledges'}


def check(ctx):
    return ctx.require('hn', r'The abc paper now acknowledges that prior work')


if __name__ == '__main__':
    run_cli(CLAIM, check)
