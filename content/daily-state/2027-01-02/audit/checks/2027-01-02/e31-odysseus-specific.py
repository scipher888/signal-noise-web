import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-odysseus-specific', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ajax and Odysseus', 'quote': 'Ajax is built specifically for Odysseus rather than general apps'}


def check(ctx):
    return ctx.require('pewdiepie', r'We don.t recommend using Ajax in other apps, because it was trained specifically for the tools in Odysseus')


if __name__ == '__main__':
    run_cli(CLAIM, check)
