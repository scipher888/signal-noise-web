import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-vm-date', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Silent Earth', 'quote': 'in macOS virtual machines set to July 15th, 2027'}


def check(ctx):
    return ctx.require('silent', r'each model ran inside a clean macOS VM set to July 15, 2027')


if __name__ == '__main__':
    run_cli(CLAIM, check)
