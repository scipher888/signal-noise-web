import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-output-price', 'artifact': 'episode', 'type': 'number', 'story': 'Ergo', 'quote': 'three dollars per million output tokens'}


def check(ctx):
    return ctx.require('amazon', r'\$3 per million output tokens')


if __name__ == '__main__':
    run_cli(CLAIM, check)
