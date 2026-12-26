import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-no-veto', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR control report', 'quote': 'under a no-veto publication contract'}


def check(ctx):
    return ctx.require('metr2', r'Under our embedded evaluation contract, Anthropic could not veto publication', note='This did not eliminate redaction or limited delay rights.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
