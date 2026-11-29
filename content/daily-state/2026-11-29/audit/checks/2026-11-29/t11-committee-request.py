import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-committee-request', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'METR report request', 'quote': 'A UK parliamentary committee gave Anthropic until December 4 to hand over an unredacted METR safety report'}


def check(ctx):
    return ctx.require('fadyeid', r'A UK parliamentary committee has given Anthropic until December 4 to produce an unredacted METR report')


if __name__ == '__main__':
    run_cli(CLAIM, check)
