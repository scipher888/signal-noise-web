import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-closed-loop', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Cooling tradeoff', 'quote': 'closed-loop cooling recirculates water with minimal ongoing loss'}


def check(ctx):
    return ctx.require('openai', r'closed-loop cooling, recirculating the same water with very little ongoing water consumption')


if __name__ == '__main__':
    run_cli(CLAIM, check)
