import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-synthesis-question', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math synthesis', 'quote': "a mathematician's question about whether AI proofs point to a grand unifying synthesis"}


def check(ctx):
    return ctx.require('framing', r'Steven Strogatz asks whether AI math claims point to a .grand unifying synthesis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
