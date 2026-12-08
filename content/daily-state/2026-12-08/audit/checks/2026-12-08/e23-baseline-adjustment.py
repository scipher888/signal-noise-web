import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-baseline-adjustment', 'artifact': 'episode', 'type': 'qualifier', 'story': 'MIT–Anthropic trial', 'quote': 'even after adjusting for prior output'}


def check(ctx):
    return ctx.require('anthropic', r'we control for early adopters. baseline productivity \(their output in the six months prior to the initial survey')


if __name__ == '__main__':
    run_cli(CLAIM, check)
