import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-substitution-regardless', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Chip export controls', 'quote': 'Beijing replaces foreign dependencies regardless of Western sales'}


def check(ctx):
    return ctx.require('ramez', r'(?:Beijing|China).*replac.*foreign dependenc.*regardless of Western sales', note='The snapshot does not supply the asserted independence from Western sales.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
