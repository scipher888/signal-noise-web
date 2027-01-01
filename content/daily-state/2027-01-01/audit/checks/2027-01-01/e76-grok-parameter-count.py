import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-grok-parameter-count', 'artifact': 'episode', 'type': 'number', 'story': 'Grok five', 'quote': 'a one point eight trillion parameter looped transformer'}


def check(ctx):
    return ctx.require('spacexsi', r'Grok 5 is a 1\.8 trillion parameter looped transformer model')


if __name__ == '__main__':
    run_cli(CLAIM, check)
