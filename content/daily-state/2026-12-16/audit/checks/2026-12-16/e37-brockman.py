import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-brockman', 'artifact': 'episode', 'type': 'attribution', 'story': 'Adaptive exploits', 'quote': 'Greg Brockman says defenders need these techniques to understand emerging attacker capabilities'}


def check(ctx):
    return ctx.require('gdb', r'defenders need to use these same techniques to understand emerging attacker capabilities')


if __name__ == '__main__':
    run_cli(CLAIM, check)
