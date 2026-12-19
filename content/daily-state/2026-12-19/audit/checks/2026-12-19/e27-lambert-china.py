import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-lambert-china', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic pretraining restrictions', 'quote': 'Nathan Lambert called the China framing short-sighted'}


def check(ctx):
    return ctx.require('natolambert', r'China as the boogeyman, feels so short sighted')


if __name__ == '__main__':
    run_cli(CLAIM, check)
