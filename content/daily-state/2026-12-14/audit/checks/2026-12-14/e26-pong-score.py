import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-pong-score', 'artifact': 'episode', 'type': 'number', 'story': 'Tracebit game traps', 'quote': 'to win thirty to zero'}


def check(ctx):
    return ctx.require('nethack', r'GPT-5\.6 Cyber.*Pong.*(?:win|won).*30\s*[-–:]\s*0')


if __name__ == '__main__':
    run_cli(CLAIM, check)
