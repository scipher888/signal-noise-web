import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e127-legibility-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI math synthesis', 'quote': 'I am genuinely split, and the hinge is human legibility'}


def check(ctx):
    return ctx.need(None, None, 'Personal assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
