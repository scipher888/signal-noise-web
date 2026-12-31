import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-compute-announcements', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok distillation', 'quote': 'no compute cuts are announced'}


def check(ctx):
    return ctx.require('houseofyogi', r'Neither company has announced any changes to their \$120 billion compute agreements', note='Supports this as the commentator’s account, not a comprehensive search of announcements.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
