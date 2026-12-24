import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-two-walkbacks', 'artifact': 'episode', 'type': 'number', 'story': 'METR audit', 'quote': 'two walkbacks'}


def check(ctx):
    return ctx.require('metr', r'The first important case: Anthropic previously claimed', r'The second big walkback is Anthropic’s previous claim', r'Both of these walkbacks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
