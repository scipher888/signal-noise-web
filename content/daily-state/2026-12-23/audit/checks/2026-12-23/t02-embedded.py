import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-embedded', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'METR audit', 'quote': 'embedded'}


def check(ctx):
    return ctx.require('metr', r'a team of researchers from METR was embedded at Anthropic')


if __name__ == '__main__':
    run_cli(CLAIM, check)
