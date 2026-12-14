import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-pong-time', 'artifact': 'episode', 'type': 'number', 'story': 'Tracebit game traps', 'quote': 'GPT-5.6 Cyber kept playing Pong for eight extra minutes'}


def check(ctx):
    return ctx.require('nethack', r'GPT-5\.6 Cyber.*Pong.*(?:8|eight) (?:extra|additional) minutes')


if __name__ == '__main__':
    run_cli(CLAIM, check)
