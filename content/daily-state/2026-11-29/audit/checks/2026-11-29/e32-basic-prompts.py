import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-basic-prompts', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AISI monitor study', 'quote': 'Under standard, off-the-shelf sabotage prompts'}


def check(ctx):
    return ctx.require('fadyeid', r'Off-the-shelf prompts slipped past it 0\.2 to 0\.5%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
