import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-metr-audit', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'METR Anthropic audit', 'quote': "METR's Anthropic audit"}


def check(ctx):
    return ctx.require('metr2', r'METR’s assessments took place.*researchers had employee-like access to Anthropic’s systems')


if __name__ == '__main__':
    run_cli(CLAIM, check)
