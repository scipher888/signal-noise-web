import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-report-ownership', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'METR control report', 'quote': "METR's Anthropic control report"}


def check(ctx):
    return ctx.require('metr2', r'Independent Assessment of Anthropic.s Agent Control and Monitoring Systems', r'author\s*=\s*\{METR\}')


if __name__ == '__main__':
    run_cli(CLAIM, check)
