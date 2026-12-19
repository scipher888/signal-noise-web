import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-june-admission', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic pretraining restrictions', 'quote': 'He admitted an invisible June safeguard was wrong'}


def check(ctx):
    return ctx.require('anthropic', r'in June, we launched a safeguard.*without telling users', r'triggering the safeguard invisibly was the wrong choice')


if __name__ == '__main__':
    run_cli(CLAIM, check)
