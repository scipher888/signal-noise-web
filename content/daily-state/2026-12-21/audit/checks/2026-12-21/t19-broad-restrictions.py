import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't19-broad-restrictions', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic pretraining policy', 'quote': 'broad research restrictions'}


def check(ctx):
    return ctx.require('anthropic', r'the blast radius.*way too large, creating issues even for AI or other work that is not directly competitive with Anthropic', note='Supports the breadth of Musk’s criticism, not a claim that all AI research is blocked.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
