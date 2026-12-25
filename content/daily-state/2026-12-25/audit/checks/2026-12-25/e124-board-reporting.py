import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e124-board-reporting', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia pivot', 'quote': 'a board-reporting compliance chief'}


def check(ctx):
    return ctx.require('nvidia', r'Nvidia will have a chief compliance officer whose organization “reports directly to the board,” Huang said', note='The role is planned.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
