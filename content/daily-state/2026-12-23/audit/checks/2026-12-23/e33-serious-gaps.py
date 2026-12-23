import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-serious-gaps', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR Anthropic audit', 'quote': 'METR reported serious gaps'}


def check(ctx):
    return ctx.require('metr', r'we were not able to find and characterize the most serious misaligned behaviors', r'we did not have access to some types of internal deployment traffic')


if __name__ == '__main__':
    run_cli(CLAIM, check)
