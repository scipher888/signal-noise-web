import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e119-prediction-qualifier', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia pivot', 'quote': 'likely keep leading'}


def check(ctx):
    return ctx.require('nvidia', r'he expects, will stay ahead there')


if __name__ == '__main__':
    run_cli(CLAIM, check)
