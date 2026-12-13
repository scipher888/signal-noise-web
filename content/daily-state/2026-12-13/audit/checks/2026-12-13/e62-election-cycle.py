import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-election-cycle', 'artifact': 'episode', 'type': 'qualifier', 'story': 'TRACE Act', 'quote': 'this cycle'}


def check(ctx):
    return ctx.require('impidev', r'at least \$45,750 during the 2025–2026 election cycle')


if __name__ == '__main__':
    run_cli(CLAIM, check)
