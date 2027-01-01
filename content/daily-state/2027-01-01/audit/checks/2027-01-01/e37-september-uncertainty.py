import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-september-uncertainty', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic privacy', 'quote': 'not clearly present in September'}


def check(ctx):
    return ctx.require('spacexsi2', r'safeguard not clearly present during Bellamy.s Sept 11 beacon')


if __name__ == '__main__':
    run_cli(CLAIM, check)
