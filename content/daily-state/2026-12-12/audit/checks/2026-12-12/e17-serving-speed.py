import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-serving-speed', 'artifact': 'episode', 'type': 'number', 'story': 'Astra launch', 'quote': 'speeding up serving by twenty-five percent'}


def check(ctx):
    return ctx.require('gpt', r'in the API, we’re increasing the speeds at which we serve both standard and fast modes by 25%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
