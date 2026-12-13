import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-earmark-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'Anthropic says its funding was earmarked for policy education rather than candidate elections'}


def check(ctx):
    return ctx.require('impidev', r'Anthropic.s July announcement earmarked both donations for Public First Action.s education and policy work and excluded their use to influence candidate elections')


if __name__ == '__main__':
    run_cli(CLAIM, check)
