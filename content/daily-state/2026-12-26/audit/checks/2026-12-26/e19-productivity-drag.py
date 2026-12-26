import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-productivity-drag', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude protein data', 'quote': 'which he called the biggest drag on internal productivity'}


def check(ctx):
    return ctx.require('opus2', r'He called Opus 5\.6.*obsession with rules is.*single greatest thing holding back our internal productivity')


if __name__ == '__main__':
    run_cli(CLAIM, check)
