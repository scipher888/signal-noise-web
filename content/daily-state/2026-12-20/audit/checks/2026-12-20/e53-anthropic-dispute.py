import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-anthropic-dispute', 'artifact': 'episode', 'type': 'attribution', 'story': 'Safety departures', 'quote': 'Anthropic disputed the claims'}


def check(ctx):
    return ctx.require('safety', r'Anthropic spokesperson Liz Fusco said the company disagrees with the claims in the lawsuit')


if __name__ == '__main__':
    run_cli(CLAIM, check)
