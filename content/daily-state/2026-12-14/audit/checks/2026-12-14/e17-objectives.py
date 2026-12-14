import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-objectives', 'artifact': 'episode', 'type': 'number', 'story': 'Tracebit game traps', 'quote': 'the lures cut attack objectives completed by twenty-one percent'}


def check(ctx):
    return ctx.require('nethack', r'the games reduced the number of objectives achieved by 21% compared with assessments in which gameplay was bypassed')


if __name__ == '__main__':
    run_cli(CLAIM, check)
