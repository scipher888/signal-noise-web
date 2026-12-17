import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-early', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini Titanium', 'quote': 'In early trials'}


def check(ctx):
    return ctx.require('gemini', r'Through an early testing program, we shared Titanium')


if __name__ == '__main__':
    run_cli(CLAIM, check)
