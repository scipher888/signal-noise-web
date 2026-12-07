import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-november-essay', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Frontier AI regulation', 'quote': 'his November essay'}


def check(ctx):
    return ctx.require('anthropic', r'Dario Amodei', r'November 2026', r'In this essay, I suggest an early outline of possible frontier AI legislation')


if __name__ == '__main__':
    run_cli(CLAIM, check)
