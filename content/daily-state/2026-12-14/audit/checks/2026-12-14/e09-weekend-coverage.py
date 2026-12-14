import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-weekend-coverage', 'artifact': 'episode', 'type': 'attribution', 'story': 'Tracebit game traps', 'quote': 'covered over the weekend by BleepingComputer'}


def check(ctx):
    return ctx.require('nethack', r'^December 12, 2026$', note='The supplied BleepingComputer article is dated Saturday, December 12, 2026.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
