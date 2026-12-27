import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-near-frontier', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia strategy', 'quote': 'near-frontier bases like Nemotron four'}


def check(ctx):
    return ctx.require('nvidia2', r'Nvidia builds a near-frontier open base with Nemotron-4')


if __name__ == '__main__':
    run_cli(CLAIM, check)
