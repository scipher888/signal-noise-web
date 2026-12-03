import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-warning-evidence-gap', 'artifact': 'episode', 'type': 'comparison', 'story': 'Reaction on X', 'quote': 'gap between urgent warning and missing evidence'}


def check(ctx):
    return ctx.require('binji_x', r'told everyone to move to the new locks immediately', r'Nobody has shown a working attack, and no break is public', note='The evidence gap is public, not a claim that no evidence exists.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
