import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-gaia-odysseus', 'artifact': 'episode', 'type': 'number', 'story': 'Ajax and Odysseus', 'quote': 'thirty-nine point seven percent inside Odysseus'}


def check(ctx):
    return ctx.require('pewdiepie2', r'Odysseus harness \(26\.2 → 39\.7%\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
