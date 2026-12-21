import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-time-response', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'the employee promised as much time as they wanted'}


def check(ctx):
    return ctx.require('openai', r'The employee told them that they had as much time as they wanted')


if __name__ == '__main__':
    run_cli(CLAIM, check)
