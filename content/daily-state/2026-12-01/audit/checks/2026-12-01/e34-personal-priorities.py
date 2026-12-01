import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-personal-priorities', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI Teammates', 'quote': 'when one teammate pushed hard for personal priorities'}


def check(ctx):
    return ctx.require('mollick', r'when a teammate pushed hard for their own interests')


if __name__ == '__main__':
    run_cli(CLAIM, check)
