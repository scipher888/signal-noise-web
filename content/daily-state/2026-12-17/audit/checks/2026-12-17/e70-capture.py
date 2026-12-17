import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-capture', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'warns of regulatory capture'}


def check(ctx):
    return ctx.require('trace', r'Prevent regulatory capture, protecting competition, consumer choice, academic research, and small businesses')


if __name__ == '__main__':
    run_cli(CLAIM, check)
