import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-evidence-inconclusive', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR Anthropic audit', 'quote': 'METR called the evidence inconclusive'}


def check(ctx):
    return ctx.require('metr', r'We believe current evidence is not decisive enough to make a confident case in either direction')


if __name__ == '__main__':
    run_cli(CLAIM, check)
