import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-successor-size', 'artifact': 'episode', 'type': 'number', 'story': 'Grok five', 'quote': 'a three point six trillion parameter successor'}


def check(ctx):
    return ctx.require('spacexsi2', r'Looped architecture and 3\.6T successor:.*a 3\.6T-parameter looped model')


if __name__ == '__main__':
    run_cli(CLAIM, check)
