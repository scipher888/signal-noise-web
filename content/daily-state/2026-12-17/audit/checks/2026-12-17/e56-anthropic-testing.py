import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-anthropic-testing', 'artifact': 'episode', 'type': 'attribution', 'story': 'Four-state lawsuit', 'quote': 'Anthropic already backed independent third-party testing'}


def check(ctx):
    return ctx.require('four2', r'independent third-party assessors.*verify the safety.*including Anthropic have already proposed')


if __name__ == '__main__':
    run_cli(CLAIM, check)
