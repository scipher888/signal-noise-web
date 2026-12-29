import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-testing-and-ban', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed', 'quote': 'urging FDA-style pre-release testing and banning open weights for powerful future models'}


def check(ctx):
    return ctx.require('snowden', r'test their models thoroughly before release', r'The ban he described would cover newer, more powerful models', r'Hinton.s other step copies the US Food and Drug Administration')


if __name__ == '__main__':
    run_cli(CLAIM, check)
