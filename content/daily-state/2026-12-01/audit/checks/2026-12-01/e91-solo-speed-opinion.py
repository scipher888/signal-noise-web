import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-solo-speed-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Shared Work', 'quote': 'Solo speed is the easy part now'}


def check(ctx):
    q = ctx.find('emollick', r'Personal AI productivity is easy; shared organizational AI is the real puzzle')
    return ctx.need('emollick', q, 'Easy is an evaluative judgment, even though a commenter expresses the same view.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
