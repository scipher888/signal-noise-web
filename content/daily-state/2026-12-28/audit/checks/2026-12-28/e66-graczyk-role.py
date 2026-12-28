import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-graczyk-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': 'Anthropic researcher Michael Graczyk'}


def check(ctx):
    return ctx.require('superalesha22', r'Michael Graczyk.*an RL researcher at Anthropic')


if __name__ == '__main__':
    run_cli(CLAIM, check)
