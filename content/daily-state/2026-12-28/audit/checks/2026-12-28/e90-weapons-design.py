import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-weapons-design', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': 'Anthropic allowed weapons-design use'}


def check(ctx):
    return ctx.require('anthropic2', r'Anthropic had already agreed to let the military use Claude to design more effective weapons, according to a September federal appeals court opinion')


if __name__ == '__main__':
    run_cli(CLAIM, check)
